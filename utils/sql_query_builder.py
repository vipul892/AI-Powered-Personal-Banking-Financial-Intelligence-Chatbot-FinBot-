import re
from datetime import date, timedelta, datetime
from decimal import Decimal, InvalidOperation
from utils.entity_extraction import BANK_ALIASES, CATEGORY_ALIASES, BILL_ALIASES, CATEGORY_LIKE_MERCHANTS

# build sql query and parameters for account 

def build_account_sql(entities, intent, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError("Authenticated user ID is required.")

    bank_name = entities.get("bank_name")
    account_type = entities.get("account_type")
    account_name = entities.get("account_name")
    account_position = entities.get("account_position")
    count = entities.get("count")
    query_type = entities.get("query_type", "list")

    allowed_types = ["savings", "salary", "current"]

    if account_type and account_type not in allowed_types:
        raise ValueError("Invalid account type.")

    # ---------------------------------------
    # 1. Base query
    # ---------------------------------------

    base_query = """
        FROM accounts
        WHERE user_id = %s
    """

    params = [authenticated_user_id]

    # ---------------------------------------
    # 2. Bank filter
    # ---------------------------------------

    if bank_name:

        base_query += " AND account_name LIKE %s"
        params.append(f"%{bank_name}%")

    # ---------------------------------------
    # 3. Account type filter
    # ---------------------------------------

    if account_type:

        if account_type == "savings":

            base_query += """
                AND LOWER(account_type) IN ('saving', 'savings')
            """

        else:

            base_query += " AND LOWER(account_type) = %s"
            params.append(account_type)

    # ---------------------------------------
    # 4. Specific account name filter
    # ---------------------------------------

    if account_name and intent == "account_name":

        # Avoid applying synthetic account names
        if account_position is None:
            base_query += " AND account_name = %s"
            params.append(account_name)

    # ---------------------------------------
    # 5. Account count query
    # ---------------------------------------

    if query_type == "count":

        sql = """
            SELECT COUNT(*) AS total_accounts
        """ + base_query

        return sql, tuple(params)

    # ---------------------------------------
    # 6. Select account details
    # ---------------------------------------

    sql = """
        SELECT
            account_id,
            account_name,
            account_type,
            current_balance
    """ + base_query

    # ---------------------------------------
    # 7. Account position
    # ---------------------------------------

    if account_position is not None:

        if intent != "account_name":
            raise ValueError(
                "Account position is only supported for account_name intent."
            )

        if account_position < 1:
            raise ValueError("Account position must be positive.")

        sql += """
            ORDER BY account_id
            LIMIT 1 OFFSET %s
        """

        params.append(account_position - 1)

        return sql, tuple(params)

    # ---------------------------------------
    # 8. Ordering
    # ---------------------------------------

    sql += " ORDER BY account_id"

    # ---------------------------------------
    # 9. Numeric result limit
    # ---------------------------------------

    if isinstance(count, int) and not isinstance(count, bool):

        if count < 1:
            raise ValueError("Account limit must be positive.")

        sql += " LIMIT %s"
        params.append(count)

    # ---------------------------------------
    # 10. Return query and parameters
    # ---------------------------------------

    return sql, tuple(params)


#---------------------------------------------------------------------------------------------------------------

# build sql query and parameters for budget

def build_budget_sql(entities, intent, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError(
            "A valid authenticated user ID is required."
        )

    allowed_intents = {
        "check_budget",
        "budget_remaining",
        "total_budget"
    }

    if intent not in allowed_intents:
        raise ValueError(f"Unsupported intent: {intent}")

    category = entities.get("category")
    year_month = entities.get("year_month")
    period = entities.get("period")
    year = entities.get("year")

    action = entities.get("budget_action", "status")

    allowed_actions = {
        "remaining",
        "limit",
        "exceeded",
        "status",
        "total"
    }

    if action not in allowed_actions:
        raise ValueError(
            f"Invalid budget action: {action}"
        )

    if category:
        category = category.strip().lower()

    # ==================================================
    # 1. YEARLY TOTAL BUDGET
    # ==================================================

    if intent == "total_budget" or action == "total":

        if year is None:
            raise ValueError(
                "A year is required for total budget."
            )

        try:
            year = int(year)
        except (ValueError, TypeError):
            raise ValueError("Invalid budget year.")

        if not 2000 <= year <= 2100:
            raise ValueError(
                "Year must be between 2000 and 2100."
            )

        sql = """
            SELECT
                b.category,
                %s AS budget_year,

                SUM(b.budget_amount) AS total_budget

            FROM budgets b

            WHERE b.user_id = %s

              AND b.budget_month >= %s

              AND b.budget_month < %s
        """

        params = [
            year,
            authenticated_user_id,
            f"{year}-01",
            f"{year + 1}-01"
        ]

        if category:

            sql += """
                AND LOWER(TRIM(b.category)) = %s
            """

            params.append(category)

        sql += """
            GROUP BY b.category
            ORDER BY b.category
        """

        return sql, tuple(params)

    # ==================================================
    # 2. MONTHLY BUDGET VALIDATION
    # ==================================================

    if not category:
        raise ValueError(
            "Budget category is required."
        )

    # ==================================================
    # 3. RESOLVE REQUESTED MONTH
    # ==================================================

    if year_month:

        if not re.fullmatch(
            r"20\d{2}-(0[1-9]|1[0-2])",
            year_month
        ):
            raise ValueError(
                "Invalid year_month. Use YYYY-MM format."
            )

        start_date = datetime.strptime(
            year_month,
            "%Y-%m"
        ).date()

    elif period == "this_month":

        start_date = date.today().replace(day=1)

    elif period == "last_month":

        today = date.today()
        first_day = today.replace(day=1)

        last_month = first_day.fromordinal(
            first_day.toordinal() - 1
        )

        start_date = last_month.replace(day=1)

    elif period == "next_month":

        today = date.today()

        if today.month == 12:
            start_date = date(
                today.year + 1, 1, 1
            )
        else:
            start_date = date(
                today.year,
                today.month + 1,
                1
            )

    else:
        raise ValueError(
            "A valid year_month or period is required."
        )

    # ==================================================
    # 4. CALCULATE MONTH RANGE
    # ==================================================

    if start_date.month == 12:

        end_date = date(
            start_date.year + 1,
            1,
            1
        )

    else:

        end_date = date(
            start_date.year,
            start_date.month + 1,
            1
        )

    month_key = start_date.strftime("%Y-%m")

    # ==================================================
    # 5. MONTHLY BUDGET SQL
    # ==================================================

    sql = """
        SELECT
            b.category,

            b.budget_month AS budget_month,

            b.budget_amount AS budget_limit,

            COALESCE(SUM(t.amount), 0)
                AS total_spent,

            b.budget_amount -
                COALESCE(SUM(t.amount), 0)
                AS remaining_budget,

            CASE
                WHEN COALESCE(SUM(t.amount), 0)
                     > b.budget_amount
                THEN 1
                ELSE 0
            END AS budget_exceeded,

            GREATEST(
                COALESCE(SUM(t.amount), 0)
                - b.budget_amount,
                0
            ) AS exceeded_amount

        FROM budgets b

        LEFT JOIN transactions t

            ON t.user_id = b.user_id

            AND LOWER(TRIM(t.category))
                = LOWER(TRIM(b.category))

            AND t.transaction_date >= %s

            AND t.transaction_date < %s

            AND LOWER(TRIM(t.transaction_type))
                IN ('debit', 'expense')

        WHERE b.user_id = %s

          AND LOWER(TRIM(b.category)) = %s

          AND b.budget_month = %s

        GROUP BY
            b.category,
            b.budget_month,
            b.budget_amount

        ORDER BY b.budget_month
    """

    params = (
        start_date,
        end_date,
        authenticated_user_id,
        category,
        month_key
    )

    return sql, params


#------------------------------------------------------------------------------------------------------

# build category sql query and parameters

def get_month_date_range(year_month):

    if not re.fullmatch(r"20\d{2}-(0[1-9]|1[0-2])", str(year_month)):
        raise ValueError("year_month must be in YYYY-MM format.")

    year, month = map(int, year_month.split("-"))

    start_date = date(year, month, 1)

    if month == 12:
        end_date = date(year + 1, 1, 1)
    else:
        end_date = date(year, month + 1, 1)

    return start_date, end_date


def get_year_date_range(year):

    year = int(year)

    if year < 1900 or year > 2100:
        raise ValueError("Year must be between 1900 and 2100.")

    return date(year, 1, 1), date(year + 1, 1, 1)


def validate_date_range(start_date, end_date):

    if start_date is None or end_date is None:
        raise ValueError("Both start_date and end_date are required.")

    if isinstance(start_date, str):
        start_date = datetime.fromisoformat(start_date)

    if isinstance(end_date, str):
        end_date = datetime.fromisoformat(end_date)

    if start_date >= end_date:
        raise ValueError("start_date must be earlier than end_date.")

    return start_date, end_date


def build_category_sql(entities, intent, authenticated_user_id):

    # =====================================================
    # 1. VALIDATION
    # =====================================================

    if authenticated_user_id is None:
        raise ValueError("A valid authenticated user ID is required.")

    if not isinstance(authenticated_user_id, int):
        raise ValueError("authenticated_user_id must be an integer.")

    allowed_intents = {
        "category_expense",
        "category_expense_transcation",
        "spending_by_category",
        "yearly_category_expense"
    }

    if intent not in allowed_intents:
        raise ValueError(f"Unsupported category intent: {intent}")

    category = entities.get("category")
    period_type = entities.get("period_type", "all_time")
    year_month = entities.get("year_month")
    year = entities.get("year")

    # =====================================================
    # 2. CATEGORY VALIDATION
    # =====================================================

    
    if category:

        category = category.strip().lower()

        if category not in CATEGORY_LIKE_MERCHANTS:
            raise ValueError(f"Unsupported category: {category}")

    if intent in {
        "category_expense",
        "category_expense_transcation",
        "yearly_category_expense"
    } and not category:

        raise ValueError("Category is required for this intent.")

    # =====================================================
    # 3. BASE CONDITIONS
    # =====================================================

    where_conditions = [
        "t.user_id = %s",
        "LOWER(TRIM(t.transaction_type)) IN (%s, %s)"
    ]

    params = [
        authenticated_user_id,
        "debit",
        "expense"
    ]

    # =====================================================
    # 4. CATEGORY FILTER
    # =====================================================

    if category:

        where_conditions.append(
            "LOWER(TRIM(t.category)) = %s"
        )

        params.append(category)

    # =====================================================
    # 5. DATE FILTER
    # =====================================================

    # Specific month
    if period_type == "month":

        if not year_month:
            raise ValueError(
                "year_month is required for a specific-month query."
            )

        start_date, end_date = get_month_date_range(year_month)

        where_conditions.append(
            "t.transaction_date >= %s AND t.transaction_date < %s"
        )

        params.extend([start_date, end_date])

    # Specific year
    elif period_type == "year":

        if not year:
            raise ValueError(
                "year is required for a yearly query."
            )

        start_date, end_date = get_year_date_range(year)

        where_conditions.append(
            "t.transaction_date >= %s AND t.transaction_date < %s"
        )

        params.extend([start_date, end_date])

    # Relative periods and custom ranges
    elif period_type != "all_time":

        start_date, end_date = validate_date_range(
            entities.get("start_date"),
            entities.get("end_date")
        )

        where_conditions.append(
            "t.transaction_date >= %s AND t.transaction_date < %s"
        )

        params.extend([start_date, end_date])

    # All-time: no date filter
    elif period_type == "all_time":
        pass

    else:
        raise ValueError(
            f"Unsupported period_type: {period_type}"
        )

    where_clause = " AND ".join(where_conditions)

    # =====================================================
    # 6. CATEGORY TRANSACTION DETAILS
    # =====================================================

    if intent == "category_expense_transcation":

        sql = f"""
            SELECT
                t.transaction_id,
                t.transaction_date,
                t.transaction_type,
                t.category,
                t.merchant,
                t.description,
                t.amount,
                t.payment_method,
                t.account_id

            FROM transactions t

            WHERE {where_clause}

            ORDER BY
                t.transaction_date DESC,
                t.transaction_id DESC
        """

        return sql, tuple(params)

    # =====================================================
    # 7. YEARLY CATEGORY EXPENSE
    # =====================================================

    elif intent == "yearly_category_expense":

        sql = f"""
            SELECT
                t.category,

                YEAR(t.transaction_date) AS expense_year,

                COUNT(*) AS transaction_count,

                COALESCE(SUM(t.amount), 0) AS total_expense,

                COALESCE(AVG(t.amount), 0) AS average_expense,

                COALESCE(MAX(t.amount), 0) AS highest_expense,

                COALESCE(MIN(t.amount), 0) AS lowest_expense

            FROM transactions t

            WHERE {where_clause}

            GROUP BY
                t.category,
                YEAR(t.transaction_date)

            ORDER BY expense_year DESC
        """

        return sql, tuple(params)

    # =====================================================
    # 8. SPENDING BY CATEGORY
    # =====================================================

    elif intent == "spending_by_category":

        sql = f"""
            SELECT
                t.category,

                COUNT(*) AS transaction_count,

                COALESCE(SUM(t.amount), 0) AS total_expense,

                COALESCE(AVG(t.amount), 0) AS average_expense

            FROM transactions t

            WHERE {where_clause}

            GROUP BY t.category

            ORDER BY total_expense DESC
        """

        return sql, tuple(params)

    # =====================================================
    # 9. TOTAL EXPENSE FOR A PARTICULAR CATEGORY
    # =====================================================

    elif intent == "category_expense":

        sql = f"""
            SELECT
                t.category,

                COUNT(*) AS transaction_count,

                COALESCE(SUM(t.amount), 0) AS total_expense,

                COALESCE(AVG(t.amount), 0) AS average_expense,

                COALESCE(MAX(t.amount), 0) AS highest_expense,

                COALESCE(MIN(t.amount), 0) AS lowest_expense

            FROM transactions t

            WHERE {where_clause}

            GROUP BY t.category
        """

        return sql, tuple(params)
    
#------------------------------------------------------------------------------------------------------

# build sql query and param for balance


def build_balance_sql(entities, intent, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError("A valid authenticated user ID is required.")

    if not isinstance(authenticated_user_id, int):
        raise ValueError("authenticated_user_id must be an integer.")

    # -------------------------------------------------
    # 1. Total balance across all accounts
    # -------------------------------------------------
    if intent == "total_balance":

        sql = """
            SELECT
                COUNT(*) AS total_accounts,
                COALESCE(SUM(current_balance), 0) AS total_balance
            FROM accounts
            WHERE user_id = %s
        """

        return sql, (authenticated_user_id,)

    # -------------------------------------------------
    # 2. Check balance of a specific/matching account
    # -------------------------------------------------
    elif intent == "check_balance":

        # bank_name = entities.get("bank_name")
        bank_name = entities.get("bank_name")
        account_type = entities.get("account_type")
        account_id = entities.get("account_id")

        where_conditions = ["user_id = %s"]
        params = [authenticated_user_id]

        # -------------------------------------------------
        # Account ID validation
        # -------------------------------------------------
        if account_id is not None:

            if not isinstance(account_id, int) or account_id <= 0:
                raise ValueError("Invalid account ID.")

            where_conditions.append("account_id = %s")
            params.append(account_id)

        
        # -------------------------------------------------
        # Bank name validation and filtering
        # -------------------------------------------------

        if bank_name:
            
            bank_name = bank_name.lower().strip()

            bank_found = None

            for canonical_name, aliases in BANK_ALIASES.items():

                all_names = [canonical_name.lower()] + [
                alias.lower() for alias in aliases
                ]

                if bank_name in all_names:
                    bank_found = canonical_name
                    break

            if not bank_found:
                raise ValueError(
                f"Unsupported bank name: {bank_name}"
                )

            where_conditions.append(
                "LOWER(TRIM(account_name)) LIKE %s"
            )

            params.append(f"%{bank_found.lower()}%")

        # -------------------------------------------------
        # Account type validation and filtering
        # -------------------------------------------------
        if account_type:

            account_type = account_type.lower().strip()

            allowed_account_types = {
                "savings",
                "current",
                "salary"
            }

            if account_type not in allowed_account_types:
                raise ValueError(
                    f"Unsupported account type: {account_type}"
                )

            where_conditions.append(
                "LOWER(TRIM(account_type)) = %s"
            )

            params.append(account_type)

        # -------------------------------------------------
        # Final SQL
        # -------------------------------------------------
        where_clause = " AND ".join(where_conditions)

        sql = f"""
            SELECT
                account_id,
                account_name,
                account_type,
                current_balance
            FROM accounts
            WHERE {where_clause}
            ORDER BY account_id
        """

        return sql, tuple(params)

    else:
        raise ValueError(
            f"Unsupported balance intent: {intent}"
        )

#------------------------------------------------------------------------------------------------------

# build sql query and param for bill check

def build_bill_sql(entities, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError("A valid authenticated user ID is required.")

    if not isinstance(entities, dict):
        raise ValueError("Entities must be a dictionary.")

    conditions = ["b.user_id = %s"]
    params = [authenticated_user_id]

    bill_id = entities.get("bill_id")
    bill_name = entities.get("bill_name")
    category = entities.get("category")
    amount = entities.get("amount")
    due_date = entities.get("due_date")
    bill_status = entities.get("bill_status") or []
    date_filter = entities.get("date_filter")
    query_type = entities.get("query_type", "list")

    # 1. Bill ID filter
    if bill_id is not None:
        conditions.append("b.bill_id = %s")
        params.append(bill_id)

    # 2. Bill name filter
    if bill_name:
        conditions.append("LOWER(TRIM(b.bill_name)) LIKE %s")
        params.append(f"%{bill_name.lower()}%")

    # 3. Category filter
    if category:
        conditions.append("LOWER(TRIM(b.category)) = %s")
        params.append(category.lower())

    # 4. Amount filter
    if amount is not None:
        conditions.append("b.amount = %s")
        params.append(amount)

    # 5. Exact due-date filter
    if due_date:

        try:
            datetime.strptime(str(due_date), "%Y-%m-%d")
        except ValueError:
            raise ValueError("Due date must be in YYYY-MM-DD format.")

        conditions.append("DATE(b.due_date) = %s")
        params.append(due_date)

    # 6. Payment status filter
    #
    # For a specific bill status check, do not filter by requested
    # status. We need the actual DB status to answer Yes or No.
    is_specific_status_check = (
        query_type == "specific_status"
        and bool(bill_id or bill_name)
    )

    if bill_status and not is_specific_status_check:

        valid_statuses = {
            "pending",
            "paid",
            "overdue"
        }

        normalized_statuses = [
            status.lower().strip()
            for status in bill_status
            if status.lower().strip() in valid_statuses
        ]

        if normalized_statuses:

            placeholders = ", ".join(
                ["%s"] * len(normalized_statuses)
            )

            conditions.append(
                f"LOWER(TRIM(b.status)) IN ({placeholders})"
            )

            params.extend(normalized_statuses)

    # 7. Relative date filters
    if date_filter == "overdue":

        conditions.append(
            "DATE(b.due_date) < CURDATE()"
        )

        conditions.append(
            "LOWER(TRIM(b.status)) != 'paid'"
        )

    elif date_filter == "upcoming":

        conditions.append(
            "DATE(b.due_date) >= CURDATE()"
        )

        conditions.append(
            "LOWER(TRIM(b.status)) = 'pending'"
        )

    elif date_filter == "upcoming_and_overdue":

        conditions.append(
            "LOWER(TRIM(b.status)) IN ('pending', 'overdue')"
        )

    elif date_filter == "due_soon":

        conditions.append(
            "DATE(b.due_date) BETWEEN CURDATE() "
            "AND DATE_ADD(CURDATE(), INTERVAL 7 DAY)"
        )

        conditions.append(
            "LOWER(TRIM(b.status)) != 'paid'"
        )

    elif date_filter == "this_week":

        conditions.append(
            "YEARWEEK(b.due_date, 1) = YEARWEEK(CURDATE(), 1)"
        )

    elif date_filter == "today":

        conditions.append(
            "DATE(b.due_date) = CURDATE()"
        )

    # 8. Build SQL
    where_clause = " AND ".join(conditions)

    sql = f"""
        SELECT
            b.bill_id,
            b.bill_name,
            b.category,
            b.amount,
            b.due_date,
            b.status
        FROM bills AS b
        WHERE {where_clause}
        ORDER BY b.due_date ASC, b.bill_id ASC
    """

    return sql, tuple(params)



#-------------------------------------------------------------------------------------------------------

# build sql query and parameter for transaction

# =========================================================
# 1. COMMON HELPERS
# =========================================================

def get_previous_month(year_month, months_back=1):
    """Return a month in YYYY-MM format, moving backwards or forwards."""

    if not isinstance(year_month, str) or not re.fullmatch(
        r"20\d{2}-(0[1-9]|1[0-2])", year_month
    ):
        raise ValueError("Invalid month. Expected YYYY-MM.")

    year, month = map(int, year_month.split("-"))

    total_months = (year * 12) + (month - 1) - months_back

    year = total_months // 12
    month = (total_months % 12) + 1

    return f"{year:04d}-{month:02d}"


def normalize_values(value):
   
    if value is None:
        return []

    if isinstance(value, str):
        value = [value]

    if not isinstance(value, (list, tuple, set)):
        raise ValueError("Expected a string or a list of strings.")

    return [
        str(item).strip()
        for item in value
        if item is not None and str(item).strip()
    ]


def add_category_filter(entities, conditions, params):
    """Add category filtering while supporting string and list values."""

    categories = normalize_values(entities.get("category"))

    if not categories:
        return

    placeholders = ", ".join(["%s"] * len(categories))

    conditions.append(
        f"LOWER(t.category) IN ({placeholders})"
    )

    params.extend(category.lower() for category in categories)


def add_merchant_filter(entities, conditions, params):
    merchant = entities.get("merchant")

    if merchant:
        conditions.append("LOWER(t.merchant) LIKE %s")
        params.append(f"%{str(merchant).strip().lower()}%")


def add_transaction_type_filter(entities, conditions, params):
    transaction_type = entities.get("transaction_type")

    if transaction_type:
        transaction_type = str(transaction_type).strip().lower()

        conditions.append("LOWER(t.transaction_type) = %s")
        params.append(transaction_type)


def validate_year_month(year_month):
    if not isinstance(year_month, str) or not re.fullmatch(
        r"20\d{2}-(0[1-9]|1[0-2])", year_month
    ):
        raise ValueError(
            f"Invalid month: {year_month}. Expected YYYY-MM."
        )

    return year_month


# =========================================================
# 2. RELATIVE PERIOD SQL CONDITIONS
# =========================================================

def get_relative_period_condition(relative_period):

    conditions = {
        "today": """
            DATE(t.transaction_date) = CURDATE()
        """,

        "yesterday": """
            DATE(t.transaction_date) = CURDATE() - INTERVAL 1 DAY
        """,

        "this_week": """
            DATE(t.transaction_date) >=
                DATE_SUB(CURDATE(), INTERVAL WEEKDAY(CURDATE()) DAY)
            AND DATE(t.transaction_date) <= CURDATE()
        """,

        "last_week": """
            DATE(t.transaction_date) >=
                DATE_SUB(
                    DATE_SUB(CURDATE(), INTERVAL WEEKDAY(CURDATE()) DAY),
                    INTERVAL 7 DAY
                )
            AND DATE(t.transaction_date) <
                DATE_SUB(CURDATE(), INTERVAL WEEKDAY(CURDATE()) DAY)
        """,

        "this_month": """
            YEAR(t.transaction_date) = YEAR(CURDATE())
            AND MONTH(t.transaction_date) = MONTH(CURDATE())
            AND DATE(t.transaction_date) <= CURDATE()
        """,

        "last_month": """
            YEAR(t.transaction_date) = YEAR(CURDATE() - INTERVAL 1 MONTH)
            AND MONTH(t.transaction_date) = MONTH(CURDATE() - INTERVAL 1 MONTH)
        """,

        "this_year": """
            YEAR(t.transaction_date) = YEAR(CURDATE())
            AND DATE(t.transaction_date) <= CURDATE()
        """,

        "last_year": """
            YEAR(t.transaction_date) = YEAR(CURDATE()) - 1
        """,

        "this_quarter": """
            YEAR(t.transaction_date) = YEAR(CURDATE())
            AND QUARTER(t.transaction_date) = QUARTER(CURDATE())
            AND DATE(t.transaction_date) <= CURDATE()
        """,

        "last_quarter": """
            YEAR(t.transaction_date) = YEAR(CURDATE() - INTERVAL 3 MONTH)
            AND QUARTER(t.transaction_date) =
                QUARTER(CURDATE() - INTERVAL 3 MONTH)
        """,

        "last_7_days": """
            t.transaction_date >= CURDATE() - INTERVAL 6 DAY
            AND t.transaction_date < CURDATE() + INTERVAL 1 DAY
        """,

        "last_15_days": """
            t.transaction_date >= CURDATE() - INTERVAL 14 DAY
            AND t.transaction_date < CURDATE() + INTERVAL 1 DAY
        """,

        "last_30_days": """
            t.transaction_date >= CURDATE() - INTERVAL 29 DAY
            AND t.transaction_date < CURDATE() + INTERVAL 1 DAY
        """,

        "last_90_days": """
            t.transaction_date >= CURDATE() - INTERVAL 89 DAY
            AND t.transaction_date < CURDATE() + INTERVAL 1 DAY
        """,

        "last_24_hours": """
            t.transaction_date >= NOW() - INTERVAL 24 HOUR
            AND t.transaction_date <= NOW()
        """,

        "last_3_months": """
            t.transaction_date >= CURDATE() - INTERVAL 3 MONTH
            AND t.transaction_date < CURDATE() + INTERVAL 1 DAY
        """,

        "last_6_months": """
            t.transaction_date >= CURDATE() - INTERVAL 6 MONTH
            AND t.transaction_date < CURDATE() + INTERVAL 1 DAY
        """,

        "last_12_months": """
            t.transaction_date >= CURDATE() - INTERVAL 12 MONTH
            AND t.transaction_date < CURDATE() + INTERVAL 1 DAY
        """
    }

    return conditions.get(relative_period)


# =========================================================
# 3. ADD TRANSACTION DATE FILTER
# =========================================================

def add_transaction_date_filter(entities, conditions, params):

    period_type = entities.get("period_type")
    relative_period = entities.get("relative_period")

    # Relative period
    if period_type == "relative" and relative_period:

        condition = get_relative_period_condition(relative_period)

        if not condition:
            raise ValueError(
                f"Unsupported relative period: {relative_period}"
            )

        conditions.append(condition)
        return

    # Custom date range
    start_date = entities.get("start_date")
    end_date = entities.get("end_date")

    if start_date or end_date:

        if not start_date or not end_date:
            raise ValueError(
                "Both start_date and end_date are required."
            )

        if start_date > end_date:
            raise ValueError(
                "start_date cannot be later than end_date."
            )

        conditions.append("""
            t.transaction_date >= %s
            AND t.transaction_date < DATE_ADD(%s, INTERVAL 1 DAY)
        """)

        params.extend([start_date, end_date])
        return

    # Single transaction date
    transaction_date = entities.get("transaction_date")

    if transaction_date:

        conditions.append("""
            t.transaction_date >= %s
            AND t.transaction_date < DATE_ADD(%s, INTERVAL 1 DAY)
        """)

        params.extend([transaction_date, transaction_date])
        return

    # Explicit month
    year_month = entities.get("year_month")

    if year_month:

        year_month = validate_year_month(year_month)

        start_date = f"{year_month}-01"
        next_month = get_previous_month(year_month, months_back=-1)
        end_date = f"{next_month}-01"

        conditions.append("""
            t.transaction_date >= %s
            AND t.transaction_date < %s
        """)

        params.extend([start_date, end_date])
        return

    # Explicit year
    year = entities.get("year")

    if year is not None:

        try:
            year = int(year)
        except (TypeError, ValueError):
            raise ValueError("Invalid year.")

        if not 1900 <= year <= 2100:
            raise ValueError("Year must be between 1900 and 2100.")

        conditions.append("""
            t.transaction_date >= %s
            AND t.transaction_date < %s
        """)

        params.extend([
            f"{year}-01-01",
            f"{year + 1}-01-01"
        ])


# =========================================================
# 4. TRANSACTION FILTER SQL
# =========================================================

def build_transaction_filter_sql(entities, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError("A valid authenticated user ID is required.")

    conditions = ["t.user_id = %s"]
    params = [authenticated_user_id]

    # Transaction type
    add_transaction_type_filter(entities, conditions, params)

    # Category: accepts string or list
    add_category_filter(entities, conditions, params)

    # Merchant
    add_merchant_filter(entities, conditions, params)

    # Payment method
    payment_methods = normalize_values(
        entities.get("payment_method")
    )

    if payment_methods:

        placeholders = ", ".join(["%s"] * len(payment_methods))

        conditions.append(
            f"LOWER(t.payment_method) IN ({placeholders})"
        )

        params.extend(
            method.lower() for method in payment_methods
        )

    # Bank name
    bank_names = normalize_values(entities.get("bank_name"))

    if bank_names:

        bank_conditions = []

        for bank in bank_names:
            bank_conditions.append(
                "LOWER(a.account_name) LIKE %s"
            )
            params.append(f"%{bank.lower()}%")

        conditions.append(
            "(" + " OR ".join(bank_conditions) + ")"
        )

    # Account type
    account_type = entities.get("account_type")

    if account_type:
        conditions.append("LOWER(a.account_type) = %s")
        params.append(str(account_type).strip().lower())

    # Account ID
    account_id = entities.get("account_id")

    if account_id is not None:
        conditions.append("t.account_id = %s")
        params.append(account_id)

    # Amount comparison
    amount = entities.get("amount")
    amount_operator = entities.get("amount_operator")

    if amount is not None:

        allowed_operators = {">", "<", "="}

        if amount_operator not in allowed_operators:
            raise ValueError(
                "Invalid amount operator. Allowed: >, <, ="
            )

        conditions.append(
            f"t.amount {amount_operator} %s"
        )

        params.append(amount)

    # Date filters
    add_transaction_date_filter(
        entities,
        conditions,
        params
    )

    # Limit
    limit = entities.get("limit")

    sql = f"""
        SELECT
            t.transaction_id,
            t.account_id,
            t.transaction_date,
            t.transaction_type,
            t.category,
            t.merchant,
            t.description,
            t.amount,
            t.payment_method,
            a.account_name,
            a.account_type

        FROM transactions t

        LEFT JOIN accounts a
            ON t.account_id = a.account_id
            AND t.user_id = a.user_id

        WHERE {" AND ".join(conditions)}

        ORDER BY t.transaction_date DESC
    """

    if limit is not None:

        try:
            limit = int(limit)
        except (TypeError, ValueError):
            raise ValueError("Transaction limit must be an integer.")

        if not 1 <= limit <= 500:
            raise ValueError(
                "Transaction limit must be between 1 and 500."
            )

        sql += " LIMIT %s"
        params.append(limit)

    return sql, params


# =========================================================
# 5. TOTAL EXPENSE SQL
# =========================================================

def build_total_expense_sql(entities, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError("A valid authenticated user ID is required.")

    transaction_type = entities.get("transaction_type") or "debit"

    conditions = [
        "t.user_id = %s",
        "LOWER(t.transaction_type) = %s"
    ]

    params = [
        authenticated_user_id,
        str(transaction_type).strip().lower()
    ]

    # Category
    add_category_filter(entities, conditions, params)

    # Merchant
    add_merchant_filter(entities, conditions, params)

    # Date filter
    add_transaction_date_filter(
        entities,
        conditions,
        params
    )

    sql = f"""
        SELECT
            COUNT(t.transaction_id) AS total_transactions,
            COALESCE(SUM(t.amount), 0) AS total_expense,
            MIN(t.transaction_date) AS first_transaction_date,
            MAX(t.transaction_date) AS last_transaction_date

        FROM transactions t

        WHERE {" AND ".join(conditions)}
    """

    return sql, params


# =========================================================
# 6. MONTHLY COMPARISON SQL
# =========================================================

def build_monthly_comparison_sql(entities, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError("A valid authenticated user ID is required.")

    comparison_period = entities.get("comparison_period")
    months = entities.get("comparison_months") or []

    current_month = datetime.now().strftime("%Y-%m")

    # Two explicitly supplied months
    if comparison_period == "two_explicit_months":

        if not isinstance(months, (list, tuple)) or len(months) < 2:
            raise ValueError(
                "Two months are required for comparison."
            )

        comparison_months = list(months[:2])

    # Explicit month versus previous month
    elif comparison_period == "previous_month":

        month = (
            entities.get("comparison_month")
            or entities.get("year_month")
        )

        if not month:
            raise ValueError(
                "A month is required for comparison."
            )

        month = validate_year_month(month)

        comparison_months = [
            get_previous_month(month),
            month
        ]

    # Current month versus previous month
    elif comparison_period == "current_vs_previous_month":

        comparison_months = [
            get_previous_month(current_month),
            current_month
        ]

    # Previous month versus the month before it
    elif comparison_period == "previous_vs_month_before":

        comparison_months = [
            get_previous_month(current_month, 2),
            get_previous_month(current_month)
        ]

    # Previous two completed calendar months
    elif comparison_period == "last_two_months":

        comparison_months = [
            get_previous_month(current_month, 2),
            get_previous_month(current_month)
        ]

    # Previous three completed calendar months
    elif comparison_period == "last_three_months":

        comparison_months = [
            get_previous_month(current_month, 3),
            get_previous_month(current_month, 2),
            get_previous_month(current_month)
        ]

    # Default: current month versus previous month
    else:

        comparison_months = [
            get_previous_month(current_month),
            current_month
        ]

    # Validate all months
    comparison_months = [
        validate_year_month(month)
        for month in comparison_months
    ]

    # Remove duplicates while preserving order
    comparison_months = list(dict.fromkeys(comparison_months))

    if len(comparison_months) < 2:
        raise ValueError(
            "At least two different months are required."
        )

    entities["comparison_months"] = comparison_months

    placeholders = ", ".join(
        ["%s"] * len(comparison_months)
    )

    conditions = [
        "t.user_id = %s",
        f"""
            DATE_FORMAT(t.transaction_date, '%Y-%m')
            IN ({placeholders})
        """
    ]

    params = [
        authenticated_user_id,
        *comparison_months
    ]

    # Transaction type
    add_transaction_type_filter(
        entities,
        conditions,
        params
    )

    # Category
    add_category_filter(
        entities,
        conditions,
        params
    )

    # Merchant
    add_merchant_filter(
        entities,
        conditions,
        params
    )

    sql = f"""
        SELECT
            DATE_FORMAT(t.transaction_date, '%Y-%m')
                AS transaction_month,

            COUNT(t.transaction_id) AS transaction_count,

            COALESCE(SUM(t.amount), 0)
                AS transaction_amount,

            COALESCE(AVG(t.amount), 0)
                AS average_transaction_amount

        FROM transactions t

        WHERE {" AND ".join(conditions)}

        GROUP BY DATE_FORMAT(t.transaction_date, '%Y-%m')

        ORDER BY transaction_month ASC
    """

    return sql, params


# =========================================================
# 7. MAIN TRANSACTION SQL DISPATCHER
# =========================================================

def build_transaction_sql(
    entities,
    authenticated_user_id,
    intent=None
):

    # Allow intent to be passed separately or through entities
    intent = intent or entities.get("intent")

    if intent == "check_transaction_transaction_filters":

        return build_transaction_filter_sql(
            entities,
            authenticated_user_id
        )

    elif intent == "total_expense_transcation":

        return build_total_expense_sql(
            entities,
            authenticated_user_id
        )

    elif intent == "monthly_comparison_transcation":

        return build_monthly_comparison_sql(
            entities,
            authenticated_user_id
        )

    else:

        raise ValueError(
            f"Unsupported transaction intent: {intent}"
        )
   
#---------------------------------------------------------------------------------------------------------

# build sql query and parameters for financial_goals

def build_financial_goal_sql(entities, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError(
            "A valid authenticated user ID is required."
        )

    goal_name = entities.get("goal_name")
    action = entities.get("goal_action", "details")
    scope = entities.get("goal_scope", "single")
    sort_by = entities.get("sort_by")
    sort_order = entities.get("sort_order", "ASC")

    params = [authenticated_user_id]

    # --------------------------------------------------
    # Common calculated columns
    # --------------------------------------------------

    goal_columns = """
        goal_id,
        goal_name,
        target_amount,
        current_amount,
        target_date,

        GREATEST(
            target_amount - current_amount, 0
        ) AS remaining_amount,

        ROUND(
            current_amount /
            NULLIF(target_amount, 0) * 100,
            2
        ) AS progress_percentage

    """

    base_query = """
        FROM financial_goals
        WHERE user_id = %s
    """

    # --------------------------------------------------
    # 1. Single-goal validation
    # --------------------------------------------------

    if scope == "single":

        if not goal_name:
            raise ValueError(
                "Please specify a financial goal name."
            )

        base_query += """
            AND LOWER(TRIM(goal_name)) LIKE %s
        """

        params.append(f"%{goal_name.lower()}%")

    # --------------------------------------------------
    # 2. Goal count
    # --------------------------------------------------

    if action == "goal_count":

        sql = """
            SELECT
                COUNT(*) AS goal_count
            FROM financial_goals
            WHERE user_id = %s
        """

        return sql, [authenticated_user_id]

    # --------------------------------------------------
    # 3. Aggregate calculations
    # --------------------------------------------------

    aggregate_queries = {

        "total_target_amount": """
            SELECT
                COALESCE(SUM(target_amount), 0)
                AS total_target_amount
            """ + base_query,

        "total_saved_amount": """
            SELECT
                COALESCE(SUM(current_amount), 0)
                AS total_saved_amount
            """ + base_query,

        "total_remaining_amount": """
            SELECT
                COALESCE(
                    SUM(
                        GREATEST(
                            target_amount - current_amount,
                            0
                        )
                    ),
                    0
                ) AS total_remaining_amount
            """ + base_query,

        "progress": """
            SELECT
                COALESCE(SUM(target_amount), 0)
                AS total_target_amount,

                COALESCE(SUM(current_amount), 0)
                AS total_saved_amount,

                ROUND(
                    COALESCE(SUM(current_amount), 0) /
                    NULLIF(SUM(target_amount), 0) * 100,
                    2
                ) AS progress_percentage

            """ + base_query
    }

    if action in aggregate_queries:

        return aggregate_queries[action], params

    # --------------------------------------------------
    # 4. Ranking and comparison
    # --------------------------------------------------

    ranking_queries = {

        "highest_target": """
            ORDER BY target_amount DESC
            LIMIT 1
        """,

        "lowest_target": """
            ORDER BY target_amount ASC
            LIMIT 1
        """,

        "most_saved": """
            ORDER BY current_amount DESC
            LIMIT 1
        """,

        "least_saved": """
            ORDER BY current_amount ASC
            LIMIT 1
        """,

        "nearest_deadline": """
            AND target_date >= CURDATE()
            ORDER BY target_date ASC
            LIMIT 1
        """,

        "latest_deadline": """
            ORDER BY target_date DESC
            LIMIT 1
        """,

        "closest_to_completion": """
            ORDER BY
                GREATEST(
                    target_amount - current_amount, 0
                ) ASC
            LIMIT 1
        """,

        "furthest_from_target": """
            ORDER BY
                GREATEST(
                    target_amount - current_amount, 0
                ) DESC
            LIMIT 1
        """
    }

    if action in ranking_queries:

        sql = (
            "SELECT " + goal_columns +
            base_query +
            ranking_queries[action]
        )

        return sql, params

    # --------------------------------------------------
    # 5. Sorting all goals
    # --------------------------------------------------

    sort_columns = {

        "target_amount": "target_amount",

        "target_date": "target_date",

        "remaining_amount": "remaining_amount"
    }

    if scope == "all" and sort_by:

        sort_column = sort_columns.get(sort_by)

        if not sort_column:
            raise ValueError("Invalid goal sorting field.")

        if sort_order not in ("ASC", "DESC"):
            raise ValueError("Invalid sorting order.")

        order_query = f"""
            ORDER BY {sort_column} {sort_order}
        """

    else:

        order_query = """
            ORDER BY target_date ASC
        """

    # --------------------------------------------------
    # 6. Single-goal and all-goal details
    # --------------------------------------------------

    sql = (
        "SELECT " +
        goal_columns +
        base_query +
        order_query
    )

    return sql, params

#---------------------------------------------------------------------------------------------------------

# build sql query and parameters for recent_transactions


def build_recent_transaction_sql(entities, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError(
            "A valid authenticated user ID is required."
        )

    limit = entities.get("limit", 10)
    bank_name = entities.get("bank_name")
    account_type = entities.get("account_type")
    account_name = entities.get("account_name")
    category = entities.get("category")
    transaction_type = entities.get("transaction_type")
    period = entities.get("period")
    sort_by = entities.get(
        "sort_by", "transaction_date_desc"
    )

    # --------------------------------------------------
    # 1. Validate limit
    # --------------------------------------------------

    try:
        limit = int(limit)
    except (TypeError, ValueError):
        raise ValueError("Transaction limit must be an integer.")

    if not 1 <= limit <= 100:
        raise ValueError(
            "Transaction limit must be between 1 and 100."
        )

    # --------------------------------------------------
    # 2. Base SQL
    # --------------------------------------------------

    sql = """
        SELECT

            t.transaction_id,
            t.user_id,
            t.account_id,
            t.transaction_date,
            t.transaction_type,
            t.category,
            t.merchant,
            t.description,
            t.amount,
            t.payment_method,

            a.account_name,
            a.account_type

        FROM transactions t

        INNER JOIN accounts a
            ON t.account_id = a.account_id
            AND t.user_id = a.user_id

        WHERE t.user_id = %s
    """

    params = [authenticated_user_id]

    # --------------------------------------------------
    # 3. Bank filter
    # --------------------------------------------------

    if bank_name:

        sql += """
            AND LOWER(a.account_name) LIKE %s
        """

        params.append(
            f"%{bank_name.lower()}%"
        )

    # --------------------------------------------------
    # 4. Account type filter
    # --------------------------------------------------

    if account_type:

        sql += """
            AND LOWER(a.account_type) = %s
        """

        params.append(
            account_type.lower()
        )

    # --------------------------------------------------
    # 5. Specific account name filter
    # --------------------------------------------------

    if account_name and not bank_name:

        sql += """
            AND LOWER(a.account_name) LIKE %s
        """

        params.append(
            f"%{account_name.lower()}%"
        )

    # --------------------------------------------------
    # 6. Category filter
    # --------------------------------------------------

    if category:

        sql += """
            AND LOWER(TRIM(t.category)) = %s
        """

        params.append(
            category.lower()
        )

    # --------------------------------------------------
    # 7. Debit / credit filter
    # --------------------------------------------------

    if transaction_type:

        if transaction_type not in ("debit", "credit"):
            raise ValueError(
                "Invalid transaction type."
            )

        sql += """
            AND LOWER(t.transaction_type) = %s
        """

        params.append(transaction_type)

    # --------------------------------------------------
    # 8. Relative date filter
    # --------------------------------------------------

    if period == "today":

        sql += """
            AND t.transaction_date = CURDATE()
        """

    elif period == "yesterday":

        sql += """
            AND t.transaction_date = DATE_SUB(
                CURDATE(), INTERVAL 1 DAY
            )
        """

    elif period == "this_week":

        sql += """
            AND YEARWEEK(t.transaction_date, 1)
                = YEARWEEK(CURDATE(), 1)
        """

    elif period == "this_month":

        sql += """
            AND YEAR(t.transaction_date) = YEAR(CURDATE())
            AND MONTH(t.transaction_date) = MONTH(CURDATE())
        """

    elif isinstance(period, dict):

        if period.get("type") == "last_n_days":

            days = period.get("days")

            if not isinstance(days, int) or not 1 <= days <= 365:
                raise ValueError(
                    "Date period must be between 1 and 365 days."
                )

            sql += """
                AND t.transaction_date >= DATE_SUB(
                    CURDATE(), INTERVAL %s DAY
                )
                AND t.transaction_date < DATE_ADD(
                    CURDATE(), INTERVAL 1 DAY
                )
            """

            params.append(days)

    # --------------------------------------------------
    # 9. Sorting
    # --------------------------------------------------

    sort_columns = {
        "transaction_date_desc": "t.transaction_date DESC, t.transaction_id DESC",
        "transaction_date_asc": "t.transaction_date ASC, t.transaction_id ASC",
        "amount_desc": "t.amount DESC",
        "amount_asc": "t.amount ASC"
    }

    if sort_by not in sort_columns:
        raise ValueError("Invalid transaction sorting option.")

    sql += f"""
        ORDER BY {sort_columns[sort_by]}
    """

    # --------------------------------------------------
    # 10. Limit
    # --------------------------------------------------

    sql += """
        LIMIT %s
    """

    params.append(limit)

    return sql, params

#--------------------------------------------------------------------------------------------------------

# build sql and parameters for check_income intent

def build_total_income_sql(entities, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError(
            "A valid authenticated user ID is required."
        )

    year_month = entities.get("year_month")
    period_type = entities.get("period_type", "all_time")

    conditions = [
        "user_id = %s",
        "LOWER(TRIM(transaction_type)) IN (%s, %s)"
    ]

    params = [
        authenticated_user_id,
        "credit",
        "deposit"
    ]

    # =====================================================
    # 1. SPECIFIC MONTH: YYYY-MM
    # =====================================================

    if (
        year_month
        and year_month not in ("this_month", "last_month")
    ):

        try:
            month_date = datetime.strptime(
                year_month, "%Y-%m"
            )

        except ValueError:
            raise ValueError(
                "Invalid year_month. Expected YYYY-MM."
            )

        start_date = month_date.replace(day=1)

        if month_date.month == 12:
            next_month = datetime(
                month_date.year + 1, 1, 1
            )
        else:
            next_month = datetime(
                month_date.year,
                month_date.month + 1,
                1
            )

        conditions.append("transaction_date >= %s")
        conditions.append("transaction_date < %s")

        params.extend([start_date, next_month])

    # =====================================================
    # 2. DATE RANGE FILTER
    # Used for custom range, rolling periods and dates
    # =====================================================

    elif (
        entities.get("start_date") is not None
        and entities.get("end_date") is not None
    ):

        start_date = entities["start_date"]
        end_date = entities["end_date"]

        conditions.append("transaction_date >= %s")
        conditions.append("transaction_date < %s")

        params.extend([start_date, end_date])

    # =====================================================
    # 3. FALLBACK: THIS MONTH
    # =====================================================

    elif year_month == "this_month":

        conditions.append(
            "transaction_date >= DATE_FORMAT("
            "CURDATE(), '%Y-%m-01')"
        )

        conditions.append(
            "transaction_date < DATE_ADD("
            "DATE_FORMAT(CURDATE(), '%Y-%m-01'), "
            "INTERVAL 1 MONTH)"
        )

    # =====================================================
    # 4. FALLBACK: LAST MONTH
    # =====================================================

    elif year_month == "last_month":

        conditions.append(
            "transaction_date >= DATE_SUB("
            "DATE_FORMAT(CURDATE(), '%Y-%m-01'), "
            "INTERVAL 1 MONTH)"
        )

        conditions.append(
            "transaction_date < DATE_FORMAT("
            "CURDATE(), '%Y-%m-01')"
        )

    # =====================================================
    # 5. BUILD FINAL SQL
    # =====================================================

    where_clause = " AND ".join(conditions)

    sql = f"""
        SELECT
            COALESCE(SUM(amount), 0) AS total_income,
            COUNT(*) AS transaction_count,
            MIN(transaction_date) AS first_income_date,
            MAX(transaction_date) AS last_income_date
        FROM transactions
        WHERE {where_clause}
    """

    return sql, params


#--------------------------------------------------------------------------------------------------------

# build sql query and parameters for total_saving

def build_total_savings_sql(entities, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError("A valid authenticated user ID is required.")

    savings_scope = entities.get("savings_scope", "all_goals")
    goal_name = entities.get("goal_name")

    conditions = ["user_id = %s"]

    params = [authenticated_user_id]

    # Specific financial goal
    if savings_scope == "specific_goal":

        if not goal_name:
            raise ValueError("Goal name is required.")

        conditions.append("LOWER(TRIM(goal_name)) LIKE %s")
        params.append(f"%{goal_name.strip().lower()}%")

    elif savings_scope != "all_goals":
        raise ValueError("Invalid savings scope.")

    where_clause = " AND ".join(conditions)

    sql = f"""
        SELECT
            COUNT(goal_id) AS total_goals,
            COALESCE(SUM(current_amount), 0) AS total_saved,
            COALESCE(SUM(target_amount), 0) AS total_target
        FROM financial_goals
        WHERE {where_clause}
    """

    return sql, params

#---------------------------------------------------------------------------------------------

# build sql query and parameters for personal_info

def build_user_profile_sql(entities, authenticated_user_id):

    if authenticated_user_id is None:
        raise ValueError("A valid authenticated user ID is required.")

    sql = """
        SELECT
            user_id,
            CONCAT_WS(' ', first_name, last_name) AS account_holder,
            username,
            email,
            city,
            created_at
        FROM users
        WHERE user_id = %s
        LIMIT 1
    """

    params = (authenticated_user_id,)

    return sql, params