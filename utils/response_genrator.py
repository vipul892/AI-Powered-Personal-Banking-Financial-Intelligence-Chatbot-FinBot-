from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation


def generate_account_response(result, entities, intent):

    entities = entities or {}

    account_type = entities.get("account_type")
    bank_name = entities.get("bank_name")
    account_name = entities.get("account_name")
    query_type = entities.get("query_type", "list")

    # -----------------------------------------------------
    # 1. FORMAT AMOUNT
    # -----------------------------------------------------

    def format_amount(value):

        try:
            amount = Decimal(str(value or 0))
            return f"₹{amount:,.2f}"

        except (InvalidOperation, ValueError, TypeError):
            return "₹0.00"

    # -----------------------------------------------------
    # 2. FORMAT TEXT
    # -----------------------------------------------------

    def clean_text(value, default="Not available"):

        if value is None or str(value).strip() == "":
            return default

        return str(value).strip()

    # -----------------------------------------------------
    # 3. FORMAT ACCOUNT DETAILS
    # -----------------------------------------------------

    def format_account(row, index=None):

        name = clean_text(row.get("account_name"))
        acc_type = clean_text(row.get("account_type")).title()
        account_id = clean_text(row.get("account_id"))
        balance = format_amount(row.get("current_balance"))

        heading = f"**{index}. {name}**" if index else f"**{name}**"

        return (
            f"{heading}\n\n"
            f"   - Account ID: {account_id}\n"
            f"   - Account Type: {acc_type}\n"
            f"   - Current Balance: {balance}"
        )

    # -----------------------------------------------------
    # 4. NO RESULTS
    # -----------------------------------------------------

    if not result:

        if account_name:
            return (
                f"I couldn't find an account named **{account_name}**. "
                "Please check the account name and try again."
            )

        if account_type and bank_name:
            return (
                f"You don't have any **{account_type.title()}** accounts "
                f"with **{bank_name}** linked to your profile."
            )

        if account_type:
            return (
                f"You don't have any **{account_type.title()}** accounts "
                "linked to your profile."
            )

        if bank_name:
            return (
                f"I couldn't find any accounts linked to **{bank_name}**."
            )

        return (
            "You don't have any bank accounts linked to your profile."
        )

    # -----------------------------------------------------
    # 5. ACCOUNT COUNT
    # -----------------------------------------------------

    if query_type == "count":

        total = int(result[0].get("total_accounts", 0))

        if account_type and bank_name:

            return (
                f"You have **{total}** "
                f"**{account_type.title()}** account(s) "
                f"with **{bank_name}**."
            )

        if account_type:

            return (
                f"You have **{total}** "
                f"**{account_type.title()}** account(s) "
                "linked to your profile."
            )

        if bank_name:

            return (
                f"You have **{total}** bank account(s) "
                f"with **{bank_name}**."
            )

        return (
            f"You have **{total}** bank account(s) "
            "linked to your profile."
        )

    # -----------------------------------------------------
    # 6. SPECIFIC ACCOUNT
    # -----------------------------------------------------

    if intent == "account_name" and len(result) == 1:

        return (
            "### 🏦 Account Details\n\n"
            f"{format_account(result[0])}"
        )

    # -----------------------------------------------------
    # 7. RESPONSE HEADING
    # -----------------------------------------------------

    if intent == "account_type":

        if account_type:

            heading = (
                f"### 🏦 Your {account_type.title()} Accounts\n\n"
            )

        else:

            heading = "### 🏦 Your Bank Accounts\n\n"

    elif intent == "list_accounts":

        heading = "### 🏦 Your Registered Bank Accounts\n\n"

    else:

        heading = "### 🏦 Your Account Details\n\n"

    # -----------------------------------------------------
    # 8. MULTIPLE ACCOUNT DETAILS
    # -----------------------------------------------------

    account_details = []

    for index, row in enumerate(result, start=1):

        account_details.append(
            format_account(row, index)
        )

    response = (
        heading
        + "\n\n---\n\n".join(account_details)
    )

    # -----------------------------------------------------
    # 9. TOTAL ACCOUNT BALANCE
    # -----------------------------------------------------

    if len(result) > 1:

        try:

            total_balance = sum(
                Decimal(str(row.get("current_balance") or 0))
                for row in result
            )

            response += (
                "\n\n---\n\n"
                "### 💰 Combined Account Balance\n\n"
                f"**{format_amount(total_balance)}**"
            )

        except (InvalidOperation, ValueError, TypeError):
            pass

    return response.strip()

#-----------------------------------------------------------------------------------------

# budget releate response

def generate_budget_response(result, entities, intent):

    entities = entities or {}

    category = entities.get("category")
    action = entities.get("budget_action", "status")
    year = entities.get("year")

    # -----------------------------------------------------
    # 1. FORMAT AMOUNT
    # -----------------------------------------------------

    def to_decimal(value):

        try:
            return Decimal(str(value or 0))

        except (InvalidOperation, ValueError, TypeError):
            return Decimal("0")

    def format_amount(value):

        return f"₹{to_decimal(value):,.2f}"

    # -----------------------------------------------------
    # 2. FORMAT TEXT
    # -----------------------------------------------------

    def clean_text(value, default="Not available"):

        if value is None or str(value).strip() == "":
            return default

        return str(value).strip()

    # -----------------------------------------------------
    # 3. FORMAT MONTH
    # -----------------------------------------------------

    def format_month(value):

        if value is None:
            return "Not available"

        return str(value).strip()

    # -----------------------------------------------------
    # 4. NO RESULTS
    # -----------------------------------------------------

    if not result:

        if intent == "total_budget":

            if category and year:
                return (
                    f"I couldn't find any **{category.title()}** "
                    f"budget records for **{year}**."
                )

            if category:
                return (
                    f"I couldn't find any **{category.title()}** "
                    "budget records."
                )

            return (
                f"I couldn't find any budget records for **{year}**."
                if year
                else "I couldn't find any budget records."
            )

        if category:

            return (
                f"You haven't set a budget for "
                f"**{category.title()}** for the requested period."
            )

        return (
            "I couldn't find any budget records "
            "for the requested period."
        )

    # -----------------------------------------------------
    # 5. ANNUAL TOTAL BUDGET
    # -----------------------------------------------------

    if intent == "total_budget":

        total_budget = sum(
            (
                to_decimal(row.get("total_budget"))
                for row in result
            ),
            Decimal("0")
        )

        response_year = (
            year
            if year is not None
            else result[0].get("budget_year")
        )

        if category:

            heading = (
                f"### 📊 Annual {category.title()} Budget"
            )

        else:

            heading = "### 📊 Annual Budget Summary"

        response = (
            f"{heading}\n\n"
            f"**Year:** {clean_text(response_year)}\n\n"
            f"**Total Budget:** {format_amount(total_budget)}"
        )

        return response

    # -----------------------------------------------------
    # 6. MONTHLY BUDGET RESPONSES
    # -----------------------------------------------------

    response = []

    for index, row in enumerate(result, start=1):

        category_name = clean_text(
            row.get("category")
        ).title()

        month = format_month(
            row.get("budget_month")
        )

        budget_limit = to_decimal(
            row.get("budget_limit")
        )

        total_spent = to_decimal(
            row.get("total_spent")
        )

        # Calculate remaining if SQL does not return it.
        remaining = to_decimal(
            row.get("remaining_budget")
            if row.get("remaining_budget") is not None
            else budget_limit - total_spent
        )

        # Calculate exceeded amount if SQL does not return it.
        exceeded_amount = to_decimal(
            row.get("exceeded_amount")
            if row.get("exceeded_amount") is not None
            else max(total_spent - budget_limit, Decimal("0"))
        )

        budget_exceeded = (
            row.get("budget_exceeded")
            if row.get("budget_exceeded") is not None
            else total_spent > budget_limit
        )

        budget_exceeded = bool(budget_exceeded)

        # -------------------------------------------------
        # 7. SPENDING PERCENTAGE
        # -------------------------------------------------

        if budget_limit > 0:

            percentage = (
                total_spent / budget_limit
            ) * 100

        else:

            percentage = Decimal("0")

        # -------------------------------------------------
        # 8. BUDGET STATUS
        # -------------------------------------------------

        if budget_exceeded:

            status = "Over Budget"

        elif remaining == 0:

            status = "Budget Fully Used"

        else:

            status = "Within Budget"

        # -------------------------------------------------
        # 9. BUDGET LIMIT
        # -------------------------------------------------

        if action == "limit":

            message = (
                f"### 📊 {category_name} Budget\n\n"
                f"**Month:** {month}\n\n"
                f"**Budget Limit:** {format_amount(budget_limit)}"
            )

        # -------------------------------------------------
        # 10. REMAINING BUDGET
        # -------------------------------------------------

        elif action == "remaining":

            if remaining >= 0:

                message = (
                    f"### 💰 Remaining Budget\n\n"
                    f"**Category:** {category_name}\n\n"
                    f"**Month:** {month}\n\n"
                    f"**Remaining Amount:** "
                    f"{format_amount(remaining)}\n\n"
                    f"**Budget Limit:** {format_amount(budget_limit)}\n\n"
                    f"**Total Spent:** {format_amount(total_spent)}"
                )

            else:

                message = (
                    f"### ⚠️ Budget Exceeded\n\n"
                    f"You have exceeded your **{category_name}** "
                    f"budget by **{format_amount(abs(remaining))}**.\n\n"
                    f"**Month:** {month}\n\n"
                    f"**Budget Limit:** {format_amount(budget_limit)}\n\n"
                    f"**Total Spent:** {format_amount(total_spent)}"
                )

        # -------------------------------------------------
        # 11. EXCEEDED BUDGET
        # -------------------------------------------------

        elif action == "exceeded":

            if budget_exceeded:

                message = (
                    f"### ⚠️ Budget Exceeded\n\n"
                    f"Yes, you exceeded your **{category_name}** "
                    f"budget for **{month}**.\n\n"
                    f"**Exceeded Amount:** "
                    f"{format_amount(exceeded_amount)}\n\n"
                    f"**Budget Limit:** {format_amount(budget_limit)}\n\n"
                    f"**Total Spent:** {format_amount(total_spent)}"
                )

            else:

                message = (
                    f"### ✅ Budget Within Limit\n\n"
                    f"No, you haven't exceeded your "
                    f"**{category_name}** budget for **{month}**.\n\n"
                    f"**Budget Limit:** {format_amount(budget_limit)}\n\n"
                    f"**Total Spent:** {format_amount(total_spent)}\n\n"
                    f"**Remaining:** {format_amount(max(remaining, Decimal('0')))}"
                )

        # -------------------------------------------------
        # 12. BUDGET STATUS
        # -------------------------------------------------

        elif action == "status":

            message = (
                f"### 📊 Budget Summary\n\n"
                f"**Category:** {category_name}\n\n"
                f"**Month:** {month}\n\n"
                f"**Status:** {status}\n\n"
                f"---\n\n"
                f"**Budget Limit:** {format_amount(budget_limit)}\n\n"
                f"**Total Spent:** {format_amount(total_spent)}\n\n"
                f"**Remaining:** {format_amount(max(remaining, Decimal('0')))}\n\n"
                f"**Spending Percentage:** {percentage:.2f}%"
            )

        else:

            raise ValueError(
                f"Unsupported budget action: {action}"
            )

        response.append(message)

    # -----------------------------------------------------
    # 13. FINAL RESPONSE
    # -----------------------------------------------------

    return "\n\n---\n\n".join(response)


#----------------------------------------------------------------------------------------------------------

# category releate response

def generate_category_response(result, entities, intent):


    # =========================================================
    # CURRENCY FORMATTER
    # =========================================================

    def format_currency(value):

        try:
            amount = Decimal(str(value or 0))
            return f"₹{amount:,.2f}"

        except (InvalidOperation, ValueError, TypeError):
            return "₹0.00"


    # =========================================================
    # TRANSACTION DATE FORMATTER
    # =========================================================

    def format_transaction_date(value):

        if value is None:
            return "Date not available"

        if isinstance(value, datetime):
            return value.strftime("%d-%m-%Y %I:%M %p")

        if isinstance(value, date):
            return value.strftime("%d-%m-%Y")

        if isinstance(value, str):

            value = value.strip()

            if not value:
                return "Date not available"

            # Handle common SQL date/datetime strings.
            for date_format in (
                "%Y-%m-%d %H:%M:%S",
                "%Y-%m-%d %H:%M",
                "%Y-%m-%d",
                "%d-%m-%Y",
            ):

                try:

                    parsed_date = datetime.strptime(
                        value,
                        date_format
                    )

                    if "%H" in date_format:
                        return parsed_date.strftime(
                            "%d-%m-%Y %I:%M %p"
                        )

                    return parsed_date.strftime("%d-%m-%Y")

                except ValueError:
                    continue

            return value

        return str(value)


    # =========================================================
    # PERIOD DESCRIPTION
    # =========================================================

    def get_category_period_text(entities):

        entities = entities or {}

        period_type = entities.get("period_type", "all_time")

        year_month = entities.get("year_month")
        year = entities.get("year")

        start_date = entities.get("start_date")
        end_date = entities.get("end_date")

        if period_type == "month":

            return (
                f"for {year_month}"
                if year_month
                else "for the selected month"
            )

        if period_type == "year":

            return (
                f"for {year}"
                if year
                else "for the selected year"
            )

        period_labels = {

            "today": "today",
            "yesterday": "yesterday",

            "this_week": "this week",
            "last_week": "last week",
            "week_to_date": "this week to date",

            "this_month": "this month",
            "last_month": "last month",
            "month_to_date": "this month to date",

            "this_year": "this year",
            "last_year": "last year",
            "year_to_date": "this year to date",

            "this_quarter": "this quarter",
            "last_quarter": "last quarter",

            "past_24_hours": "the past 24 hours",
            "past_week": "the past 7 days",
            "past_month": "the past 30 days",

            "recently": "recently",

            "all_time": "across all available transactions"
        }

        if period_type == "custom_range":

            if start_date and end_date:

                return (
                    f"from {start_date} to {end_date}"
                )

            return "for the selected date range"

        if period_type in period_labels:

            return period_labels[period_type]

        if start_date and end_date:

            return f"from {start_date} to {end_date}"

        return "across all available transactions"


    entities = entities or {}

    category = entities.get("category")
    period_type = entities.get("period_type", "all_time")

    category_name = (
        str(category).strip().title()
        if category
        else "All Categories"
    )

    period_text = get_category_period_text(entities)

    # -----------------------------------------------------
    # 1. CURRENCY FORMATTER
    # -----------------------------------------------------

    def to_decimal(value):

        try:
            return Decimal(str(value or 0))

        except (InvalidOperation, ValueError, TypeError):
            return Decimal("0")

    def format_currency(value):

        return f"₹{to_decimal(value):,.2f}"

    # -----------------------------------------------------
    # 2. SAFE TEXT FORMATTER
    # -----------------------------------------------------

    def clean_text(value, default="Not available"):

        if value is None or str(value).strip() == "":
            return default

        return str(value).strip()

    # -----------------------------------------------------
    # 3. INTEGER FORMATTER
    # -----------------------------------------------------

    def format_count(value):

        try:
            return f"{int(value or 0):,}"

        except (ValueError, TypeError):
            return "0"

    # -----------------------------------------------------
    # 4. NO RESULTS
    # -----------------------------------------------------

    if not result:

        if intent == "spending_by_category":

            return (
                f"I couldn't find any expense transactions "
                f"{period_text}."
            )

        if intent == "yearly_category_expense":

            return (
                f"I couldn't find any **{category_name}** "
                f"expenses {period_text}."
            )

        if intent == "category_expense_transcation":

            return (
                f"I couldn't find any **{category_name}** "
                f"expense transactions {period_text}."
            )

        if intent == "category_expense":

            return (
                f"I couldn't find any **{category_name}** "
                f"expenses {period_text}."
            )

        return "No category expense records were found."

    # =====================================================
    # 5. CATEGORY EXPENSE TRANSACTIONS
    # =====================================================

    if intent == "category_expense_transcation":

        total_expense = sum(
            (
                to_decimal(row.get("amount"))
                for row in result
            ),
            Decimal("0")
        )

        response_lines = [
            f"### 💳 {category_name} Expense Transactions",
            "",
            f"**Period:** {period_text}",
            ""
        ]

        for index, row in enumerate(result, start=1):

            transaction_id = clean_text(
                row.get("transaction_id")
            )

            transaction_date = format_transaction_date(
                row.get("transaction_date")
            )

            merchant = clean_text(
                row.get("merchant"),
                "Not specified"
            )

            description = clean_text(
                row.get("description"),
                "No description"
            )

            amount = format_currency(
                row.get("amount")
            )

            payment_method = clean_text(
                row.get("payment_method"),
                "Not specified"
            )

            response_lines.extend([

                f"**{index}. Transaction Details**",
                "",
                f"- Transaction ID: {transaction_id}",
                f"- Date: {transaction_date}",
                f"- Merchant: {merchant}",
                f"- Description: {description}",
                f"- Amount: {amount}",
                f"- Payment Method: {payment_method}",
                "",
                "---",
                ""
            ])

        response_lines.extend([

            "### 📊 Expense Summary",
            "",
            f"**Total Transactions:** {format_count(len(result))}",
            "",
            f"**Total Expense:** {format_currency(total_expense)}"

        ])

        return "\n".join(response_lines)

    # =====================================================
    # 6. YEARLY CATEGORY EXPENSE
    # =====================================================

    if intent == "yearly_category_expense":

        row = result[0]

        total_expense = row.get("total_expense", 0)

        transaction_count = row.get("transaction_count", 0)

        average_expense = row.get("average_expense", 0)

        highest_expense = row.get("highest_expense", 0)

        lowest_expense = row.get("lowest_expense", 0)

        return (

            f"### 📊 Annual {category_name} Expense Summary\n\n"

            f"**Period:** {period_text}\n\n"

            "---\n\n"

            f"**Total Expense:** {format_currency(total_expense)}\n\n"

            f"**Transaction Count:** {format_count(transaction_count)}\n\n"

            f"**Average Expense:** {format_currency(average_expense)}\n\n"

            f"**Highest Expense:** {format_currency(highest_expense)}\n\n"

            f"**Lowest Expense:** {format_currency(lowest_expense)}"

        )

    # =====================================================
    # 7. SPENDING BY CATEGORY
    # =====================================================

    if intent == "spending_by_category":

        total_expense = sum(
            (
                to_decimal(row.get("total_expense"))
                for row in result
            ),
            Decimal("0")
        )

        total_transactions = sum(
            int(row.get("transaction_count") or 0)
            for row in result
        )

        response_lines = [

            "### 📊 Spending Breakdown by Category",
            "",
            f"**Period:** {period_text}",
            "",
            "---",
            ""

        ]

        for index, row in enumerate(result, start=1):

            name = clean_text(
                row.get("category"),
                "Other"
            ).title()

            amount = format_currency(
                row.get("total_expense")
            )

            count = format_count(
                row.get("transaction_count")
            )

            # Percentage contribution to total spending
            category_amount = to_decimal(
                row.get("total_expense")
            )

            percentage = (
                (category_amount / total_expense) * 100
                if total_expense > 0
                else Decimal("0")
            )

            response_lines.extend([

                f"**{index}. {name}**",
                "",
                f"- Total Expense: {amount}",
                f"- Transactions: {count}",
                f"- Spending Share: {percentage:.2f}%",
                ""

            ])

        response_lines.extend([

            "---",
            "",
            "### 💰 Overall Spending Summary",
            "",
            f"**Total Categories:** {format_count(len(result))}",
            "",
            f"**Total Transactions:** {format_count(total_transactions)}",
            "",
            f"**Total Spending:** {format_currency(total_expense)}"

        ])

        return "\n".join(response_lines)

    # =====================================================
    # 8. TOTAL CATEGORY EXPENSE
    # =====================================================

    if intent == "category_expense":

        row = result[0]

        total_expense = row.get("total_expense", 0)

        transaction_count = row.get("transaction_count", 0)

        average_expense = row.get("average_expense", 0)

        highest_expense = row.get("highest_expense", 0)

        lowest_expense = row.get("lowest_expense", 0)

        return (

            f"### 💰 {category_name} Expense Summary\n\n"

            f"**Period:** {period_text}\n\n"

            "---\n\n"

            f"**Total Expense:** {format_currency(total_expense)}\n\n"

            f"**Transaction Count:** {format_count(transaction_count)}\n\n"

            f"**Average Expense:** {format_currency(average_expense)}\n\n"

            f"**Highest Expense:** {format_currency(highest_expense)}\n\n"

            f"**Lowest Expense:** {format_currency(lowest_expense)}"

        )

    # =====================================================
    # 9. INVALID INTENT
    # =====================================================

    return (
        "I couldn't generate a response for this category query."
    )

#--------------------------------------------------------------------------------------------------------

# account_balance check response

# =========================================================
# 1. CURRENCY FORMATTER
# =========================================================

def format_balance_currency(value):

    try:
        amount = Decimal(str(value or 0))
        return f"₹{amount:,.2f}"

    except (InvalidOperation, ValueError, TypeError):
        return "₹0.00"


# =========================================================
# 2. SAFE TEXT FORMATTER
# =========================================================

def format_balance_text(value, default="Not available"):

    if value is None or str(value).strip() == "":
        return default

    return str(value).strip()


# =========================================================
# 3. BALANCE RESPONSE GENERATOR
# =========================================================

def generate_balance_response(result, entities, intent):

    entities = entities or {}

    # =====================================================
    # 4. TOTAL BANK BALANCE
    # =====================================================

    if intent == "total_balance":

        if not result:

            return (
                "I couldn't retrieve your total bank balance. "
                "Please try again later."
            )

        row = result[0]

        total_accounts = int(
            row.get("total_accounts") or 0
        )

        total_balance = row.get("total_balance") or 0

        if total_accounts == 0:

            return (
                "You don't have any bank accounts "
                "linked to your profile."
            )

        return (

            "### 💰 Your Total Bank Balance\n\n"

            "---\n\n"

            f"**Total Available Balance:** "
            f"{format_balance_currency(total_balance)}\n\n"

            f"**Total Bank Accounts:** {total_accounts}\n\n"

            "---\n\n"

            "Your combined balance across all linked "
            "bank accounts is shown above."

        )

    # =====================================================
    # 5. INDIVIDUAL / MATCHING ACCOUNT BALANCE
    # =====================================================

    elif intent == "check_balance":

        # -------------------------------------------------
        # NO RESULTS
        # -------------------------------------------------

        if not result:

            account_id = entities.get("account_id")
            bank_name = entities.get("bank_name")
            account_type = entities.get("account_type")

            if account_id is not None:

                return (
                    f"I couldn't find bank account "
                    f"**ID {account_id}** under your profile."
                )

            filters = []

            if bank_name:
                filters.append(f"**{bank_name}**")

            if account_type:
                filters.append(
                    f"**{str(account_type).title()}** account"
                )

            if filters:

                filter_text = " ".join(filters)

                return (
                    f"I couldn't find a {filter_text} "
                    "under your profile."
                )

            return (
                "I couldn't find any bank accounts "
                "under your profile."
            )

        # -------------------------------------------------
        # SINGLE ACCOUNT
        # -------------------------------------------------

        if len(result) == 1:

            row = result[0]

            account_id = format_balance_text(
                row.get("account_id")
            )

            account_name = format_balance_text(
                row.get("account_name"),
                "Bank Account"
            )

            account_type = format_balance_text(
                row.get("account_type")
            ).title()

            balance = row.get("current_balance") or 0

            return (

                "### 🏦 Your Account Balance\n\n"

                f"**Account Name:** {account_name}\n\n"

                f"**Account ID:** {account_id}\n\n"

                f"**Account Type:** {account_type}\n\n"

                "---\n\n"

                f"### 💰 Available Balance\n\n"

                f"**{format_balance_currency(balance)}**"

            )

        # -------------------------------------------------
        # MULTIPLE MATCHING ACCOUNTS
        # -------------------------------------------------

        response_lines = [

            "### 🏦 Matching Bank Accounts",
            "",
            f"I found **{len(result)}** matching accounts:",
            "",
            "---",
            ""

        ]

        total_balance = Decimal("0")

        for index, row in enumerate(result, start=1):

            account_id = format_balance_text(
                row.get("account_id")
            )

            account_name = format_balance_text(
                row.get("account_name"),
                "Bank Account"
            )

            account_type = format_balance_text(
                row.get("account_type")
            ).title()

            balance = Decimal(
                str(row.get("current_balance") or 0)
            )

            total_balance += balance

            response_lines.extend([

                f"**{index}. {account_name}**",
                "",

                f"- Account ID: {account_id}",

                f"- Account Type: {account_type}",

                f"- Available Balance: "
                f"{format_balance_currency(balance)}",

                "",

                "---",

                ""

            ])

        response_lines.extend([

            "### 💰 Matching Accounts Summary",
            "",

            f"**Total Matching Accounts:** {len(result)}",
            "",

            f"**Combined Available Balance:** "
            f"{format_balance_currency(total_balance)}"

        ])

        return "\n".join(response_lines)

    # =====================================================
    # 6. UNSUPPORTED INTENT
    # =====================================================

    else:

        raise ValueError(
            f"Unsupported balance intent: {intent}"
        )

#---------------------------------------------------------------------------------------------------
# repsone for check bills

def generate_bill_response(result, entities):

    entities = entities or {}

    query_type = entities.get("query_type", "list")
    requested_fields = entities.get("requested_fields") or []
    bill_status = entities.get("bill_status") or []

    # -----------------------------------------------------
    # 1. CURRENCY FORMATTER
    # -----------------------------------------------------

    def to_decimal(value):

        try:
            return Decimal(str(value or 0))

        except (InvalidOperation, ValueError, TypeError):
            return Decimal("0")

    def format_amount(value):

        return f"₹{to_decimal(value):,.2f}"

    # -----------------------------------------------------
    # 2. DATE FORMATTER
    # -----------------------------------------------------

    def parse_date(value):

        if value is None:
            return None

        if isinstance(value, datetime):
            return value.date()

        if isinstance(value, date):
            return value

        if isinstance(value, str):

            value = value.strip()

            if not value:
                return None

            formats = (
                "%Y-%m-%d",
                "%Y-%m-%d %H:%M:%S",
                "%d-%m-%Y",
                "%d/%m/%Y"
            )

            for fmt in formats:

                try:

                    return datetime.strptime(
                        value[:19] if "%H" in fmt else value,
                        fmt
                    ).date()

                except ValueError:
                    continue

        return None

    def format_date(value):

        parsed = parse_date(value)

        if parsed:
            return parsed.strftime("%d-%m-%Y")

        return "Not available"

    # -----------------------------------------------------
    # 3. TEXT FORMATTER
    # -----------------------------------------------------

    def clean_text(value, default="Not available"):

        if value is None or str(value).strip() == "":
            return default

        return str(value).strip()

    # -----------------------------------------------------
    # 4. BILL HELPERS
    # -----------------------------------------------------

    def get_bill_name(row):

        return clean_text(
            row.get("bill_name"),
            "Bill"
        )

    def normalize_status(value):

        return str(value or "").strip().lower()

    def get_status_label(status):

        return clean_text(status).title()

    # -----------------------------------------------------
    # 5. NO RESULTS
    # -----------------------------------------------------

    if not result:

        return (
            "I couldn't find any bills matching your request. "
            "Please check your bill name, date, or payment status."
        )

    # =====================================================
    # 6. SPECIFIC BILL STATUS CHECK
    # =====================================================

    if query_type == "specific_status":

        responses = []

        expected_statuses = [
            str(status).strip().lower()
            for status in bill_status
        ]

        for row in result:

            actual_status = normalize_status(
                row.get("status")
            )

            bill_name = get_bill_name(row)

            if (
                expected_statuses
                and actual_status in expected_statuses
            ):

                message = (
                    f"### ✅ Bill Status\n\n"
                    f"Your **{bill_name}** is "
                    f"**{get_status_label(actual_status)}**."
                )

            else:

                expected_text = (
                    ", ".join(expected_statuses).title()
                    if expected_statuses
                    else "the requested status"
                )

                message = (
                    f"### 📋 Bill Status\n\n"
                    f"Your **{bill_name}** is currently "
                    f"**{get_status_label(actual_status)}**, "
                    f"not **{expected_text}**."
                )

            responses.append(message)

        return "\n\n---\n\n".join(responses)

    # =====================================================
    # 7. SPECIFIC DUE CHECK
    # =====================================================

    if query_type == "due_check":

        responses = []

        today = date.today()

        for row in result:

            bill_name = get_bill_name(row)

            actual_status = normalize_status(
                row.get("status")
            )

            due_date = parse_date(
                row.get("due_date")
            )

            if actual_status == "paid":

                message = (
                    f"### ✅ Bill Paid\n\n"
                    f"Your **{bill_name}** has already been paid."
                )

            elif due_date is None:

                message = (
                    f"I couldn't determine the due date "
                    f"for **{bill_name}**."
                )

            elif due_date < today:

                message = (
                    f"### ⚠️ Overdue Bill\n\n"
                    f"Your **{bill_name}** is overdue.\n\n"
                    f"**Due Date:** {format_date(due_date)}"
                )

            elif due_date == today:

                message = (
                    f"### ⚠️ Bill Due Today\n\n"
                    f"Your **{bill_name}** is due today."
                )

            else:

                message = (
                    f"### 📅 Upcoming Bill\n\n"
                    f"Your **{bill_name}** is not due yet.\n\n"
                    f"**Due Date:** {format_date(due_date)}"
                )

            responses.append(message)

        return "\n\n---\n\n".join(responses)

    # =====================================================
    # 8. DUE-DATE-ONLY QUERY
    # =====================================================

    if requested_fields == ["due_date"]:

        responses = []

        for row in result:

            responses.append(
                f"**{get_bill_name(row)}**\n\n"
                f"Due Date: {format_date(row.get('due_date'))}"
            )

        return (
            "### 📅 Bill Due Dates\n\n"
            + "\n\n---\n\n".join(responses)
        )

    # =====================================================
    # 9. AMOUNT-ONLY QUERY
    # =====================================================

    if requested_fields == ["amount"]:

        responses = []

        for row in result:

            responses.append(
                f"**{get_bill_name(row)}**\n\n"
                f"Amount: {format_amount(row.get('amount'))}"
            )

        return (
            "### 💰 Bill Amounts\n\n"
            + "\n\n---\n\n".join(responses)
        )

    # =====================================================
    # 10. STATUS-ONLY QUERY
    # =====================================================

    if requested_fields == ["status"]:

        responses = []

        for row in result:

            responses.append(
                f"**{get_bill_name(row)}**\n\n"
                f"Payment Status: "
                f"**{get_status_label(row.get('status'))}**"
            )

        return (
            "### 📋 Bill Payment Status\n\n"
            + "\n\n---\n\n".join(responses)
        )

    # =====================================================
    # 11. OTHER REQUESTED FIELDS
    # =====================================================

    if requested_fields:

        field_labels = {

            "bill_name": "Bill Name",
            "bill_id": "Bill ID",
            "category": "Category",
            "amount": "Amount",
            "due_date": "Due Date",
            "status": "Payment Status"

        }

        responses = []

        for row in result:

            bill_name = get_bill_name(row)

            details = [
                f"**{bill_name}**",
                ""
            ]

            for field in requested_fields:

                if field not in field_labels:
                    continue

                if field == "bill_name":
                    value = bill_name

                elif field == "amount":
                    value = format_amount(
                        row.get("amount")
                    )

                elif field == "due_date":
                    value = format_date(
                        row.get("due_date")
                    )

                elif field == "status":
                    value = get_status_label(
                        row.get("status")
                    )

                else:
                    value = clean_text(
                        row.get(field)
                    )

                details.append(
                    f"- **{field_labels[field]}:** {value}"
                )

            responses.append(
                "\n".join(details)
            )

        return (
            "### 📋 Requested Bill Details\n\n"
            + "\n\n---\n\n".join(responses)
        )

    # =====================================================
    # 12. FULL BILL DETAILS / BILL LIST
    # =====================================================

    responses = []

    total_amount = Decimal("0")

    for index, row in enumerate(result, start=1):

        bill_name = get_bill_name(row)

        amount = to_decimal(
            row.get("amount")
        )

        total_amount += amount

        bill_id = clean_text(
            row.get("bill_id")
        )

        category = clean_text(
            row.get("category")
        )

        due_date = format_date(
            row.get("due_date")
        )

        status = get_status_label(
            row.get("status")
        )

        details = (

            f"**{index}. {bill_name}**\n\n"

            f"- Bill ID: {bill_id}\n"
            f"- Category: {category}\n"
            f"- Amount: {format_amount(amount)}\n"
            f"- Due Date: {due_date}\n"
            f"- Status: {status}"

        )

        responses.append(details)

    # -----------------------------------------------------
    # 13. RESPONSE HEADING
    # -----------------------------------------------------

    if bill_status:

        heading = (
            "### 📋 "
            + " and ".join(
                str(status).title()
                for status in bill_status
            )
            + " Bills"
        )

    else:

        heading = "### 🧾 Your Registered Bills"

    # -----------------------------------------------------
    # 14. FINAL BILL SUMMARY
    # -----------------------------------------------------

    summary = (

        "\n\n---\n\n"

        "### 💰 Bill Summary\n\n"

        f"**Total Bills:** {len(result)}\n\n"

        f"**Combined Bill Amount:** "
        f"{format_amount(total_amount)}"

    )

    return (
        heading
        + "\n\n"
        + "\n\n---\n\n".join(responses)
        + summary
    )

#---------------------------------------------------------------------------------------------------------
# response for transaction

# =========================================================
# 1. COMMON FORMATTING HELPERS
# =========================================================

def format_currency(value):

    try:
        amount = Decimal(str(value or 0))
        return f"₹{amount:,.2f}"

    except (InvalidOperation, ValueError, TypeError):
        return "₹0.00"


def format_number(value):

    try:
        return f"{int(value or 0):,}"

    except (ValueError, TypeError, OverflowError):
        return "0"


def format_decimal(value):

    try:
        return Decimal(str(value or 0))

    except (InvalidOperation, ValueError, TypeError):
        return Decimal("0")


def format_date(value):

    if value is None:
        return "Not available"

    if isinstance(value, (datetime, date)):
        return value.strftime("%d %b %Y")

    value = str(value).strip()

    formats = [
        "%Y-%m-%d",
        "%Y-%m-%d %H:%M:%S",
        "%d-%m-%Y",
        "%d/%m/%Y"
    ]

    for fmt in formats:

        try:
            return datetime.strptime(
                value[:19],
                fmt
            ).strftime("%d %b %Y")

        except ValueError:
            continue

    try:
        return datetime.fromisoformat(
            value
        ).strftime("%d %b %Y")

    except (ValueError, TypeError):
        return value


def normalize_month(value):

    if value is None:
        return None

    if isinstance(value, (datetime, date)):
        return value.strftime("%Y-%m")

    value = str(value).strip()

    formats = [
        "%Y-%m",
        "%Y-%m-%d",
        "%Y-%m-%d %H:%M:%S",
        "%B %Y",
        "%b %Y"
    ]

    for fmt in formats:

        try:
            return datetime.strptime(
                value,
                fmt
            ).strftime("%Y-%m")

        except ValueError:
            continue

    return value


def format_month(value):

    month = normalize_month(value)

    if not month:
        return "Unknown month"

    try:
        return datetime.strptime(
            month,
            "%Y-%m"
        ).strftime("%B %Y")

    except (ValueError, TypeError):
        return str(value)


def format_percentage(value):

    try:
        return f"{Decimal(str(value)):.2f}%"

    except (InvalidOperation, ValueError, TypeError):
        return "0.00%"


# =========================================================
# 2. TRANSACTION FILTER RESPONSE
# =========================================================

def generate_transaction_filter_response(result, entities):

    if not result:

        return (
            "I couldn't find any transactions matching "
            "your request. You can try changing the "
            "date range, category, or transaction filters."
        )

    total_records = len(result)

    lines = [
        "### Transaction Summary\n",
        (
            f"I found **{format_number(total_records)}** "
            f"matching transaction"
            f"{'s' if total_records != 1 else ''}."
        ),
        ""
    ]

    for index, row in enumerate(result, start=1):

        transaction_id = row.get(
            "transaction_id",
            "N/A"
        )

        transaction_date = format_date(
            row.get("transaction_date")
        )

        transaction_type = str(
            row.get("transaction_type") or "Unknown"
        ).title()

        category = str(
            row.get("category") or "Uncategorized"
        ).title()

        merchant = row.get(
            "merchant"
        ) or "Not available"

        description = row.get(
            "description"
        ) or "Not available"

        amount = format_currency(
            row.get("amount")
        )

        payment_method = str(
            row.get("payment_method") or "Not available"
        ).title()

        account_name = row.get(
            "account_name"
        ) or "Not available"

        # Transaction type indicator
        if transaction_type.lower() in ["credit", "income"]:
            amount_label = f"+{amount}"
        else:
            amount_label = f"-{amount}"

        lines.append(
            f"**{index}. {merchant}**\n"
            f"- Transaction ID: `{transaction_id}`\n"
            f"- Date: {transaction_date}\n"
            f"- Category: {category}\n"
            f"- Type: {transaction_type}\n"
            f"- Amount: **{amount_label}**\n"
            f"- Payment Method: {payment_method}\n"
            f"- Account: {account_name}\n"
            f"- Description: {description}\n"
        )

    return "\n".join(lines)


# =========================================================
# 3. TOTAL EXPENSE / INCOME RESPONSE
# =========================================================

def generate_total_expense_response(result, entities):

    if not result:

        return (
            "I couldn't find transaction records for "
            "the selected period. Please try another "
            "date range."
        )

    row = result[0]

    total_transactions = format_decimal(
        row.get("total_transactions")
    )

    total_amount = format_decimal(
        row.get("total_expense")
    )

    first_date = format_date(
        row.get("first_transaction_date")
    )

    last_date = format_date(
        row.get("last_transaction_date")
    )

    transaction_type = str(
        entities.get("transaction_type") or "debit"
    ).lower()

    if transaction_type == "credit":

        heading = "Income Summary"
        amount_label = "Total Income"
        transaction_label = "Credit Transactions"

    else:

        heading = "Expense Summary"
        amount_label = "Total Expenses"
        transaction_label = "Debit Transactions"

    response = (
        f"### {heading}\n\n"
        f"Your **{amount_label.lower()}** are "
        f"**{format_currency(total_amount)}**.\n\n"
        f"**Transaction Overview**\n\n"
        f"- **Total Transactions:** "
        f"{format_number(total_transactions)}\n"
        f"- **Transaction Type:** {transaction_label}\n"
    )

    if total_transactions > 0:

        response += (
            f"- **First Transaction:** {first_date}\n"
            f"- **Last Transaction:** {last_date}\n"
        )

    else:

        response += (
            "\nNo matching transactions were found "
            "for the selected period."
        )

    return response


# =========================================================
# 4. MONTHLY COMPARISON RESPONSE
# =========================================================

def generate_monthly_comparison_response(result, entities):

    metric = entities.get(
        "metric",
        "transaction_amount"
    )

    # -----------------------------------------------------
    # SELECT COMPARISON METRIC
    # -----------------------------------------------------

    metric_config = {
        "transaction_count": {
            "label": "Transaction Count",
            "key": "transaction_count",
            "currency": False
        },
        "transaction_amount": {
            "label": "Transaction Amount",
            "key": "transaction_amount",
            "currency": True
        },
        "average_transaction_amount": {
            "label": "Average Transaction Amount",
            "key": "average_transaction_amount",
            "currency": True
        }
    }

    config = metric_config.get(
        metric,
        metric_config["transaction_amount"]
    )

    metric_label = config["label"]
    metric_key = config["key"]
    is_currency = config["currency"]

    # -----------------------------------------------------
    # PROCESS MONTHLY SQL RESULTS
    # -----------------------------------------------------

    monthly_data = {}

    for row in result or []:

        month = normalize_month(
            row.get("transaction_month")
        )

        if not month:
            continue

        monthly_data[month] = {
            "transaction_count": format_decimal(
                row.get("transaction_count")
            ),
            "transaction_amount": format_decimal(
                row.get("transaction_amount")
            ),
            "average_transaction_amount": format_decimal(
                row.get("average_transaction_amount")
            )
        }

    # -----------------------------------------------------
    # GET COMPARISON MONTHS
    # -----------------------------------------------------

    comparison_months = entities.get(
        "comparison_months"
    ) or []

    comparison_months = [
        normalize_month(month)
        for month in comparison_months
    ]

    comparison_months = [
        month for month in comparison_months
        if month
    ]

    # Remove duplicates while maintaining order
    comparison_months = list(
        dict.fromkeys(comparison_months)
    )

    if not comparison_months:

        comparison_months = sorted(
            monthly_data.keys()
        )

    if not comparison_months:

        return (
            "I couldn't identify the months to compare. "
            "Please specify two months, such as "
            "**September 2026 and October 2026**."
        )

    # -----------------------------------------------------
    # FILL MISSING MONTHS
    # -----------------------------------------------------

    for month in comparison_months:

        if month not in monthly_data:

            monthly_data[month] = {
                "transaction_count": Decimal("0"),
                "transaction_amount": Decimal("0"),
                "average_transaction_amount": Decimal("0")
            }

    # -----------------------------------------------------
    # DISPLAY MONTHLY VALUES
    # -----------------------------------------------------

    lines = [
        "### Monthly Comparison\n",
        f"**Comparison Metric:** {metric_label}\n",
        "**Monthly Breakdown**\n"
    ]

    for month in comparison_months:

        value = monthly_data[month][metric_key]

        if is_currency:
            formatted_value = format_currency(value)
        else:
            formatted_value = format_number(value)

        lines.append(
            f"- **{format_month(month)}:** "
            f"{formatted_value}"
        )

    # -----------------------------------------------------
    # COMPARE TWO MONTHS
    # -----------------------------------------------------

    if len(comparison_months) == 2:

        previous_month = comparison_months[0]
        current_month = comparison_months[1]

        previous_value = monthly_data[
            previous_month
        ][metric_key]

        current_value = monthly_data[
            current_month
        ][metric_key]

        difference = current_value - previous_value

        if difference > 0:
            trend = "increased"
        elif difference < 0:
            trend = "decreased"
        else:
            trend = "remained unchanged"

        if previous_value != 0:

            percentage_change = (
                abs(difference) / abs(previous_value)
            ) * Decimal("100")

            lines.extend([
                "",
                "### Comparison Result",
                (
                    f"The {metric_label.lower()} "
                    f"**{trend} by "
                    f"{format_percentage(percentage_change)}**."
                )
            ])

        elif current_value > 0:

            lines.extend([
                "",
                "### Comparison Result",
                (
                    "The previous month had no recorded value, "
                    "while the current month has "
                    f"**{format_currency(current_value) if is_currency else format_number(current_value)}**."
                )
            ])

        else:

            lines.extend([
                "",
                "### Comparison Result",
                "Both months have zero values."
            ])

        difference_text = (
            format_currency(abs(difference))
            if is_currency
            else f"{format_number(abs(difference))} transactions"
        )

        lines.append(
            f"- **Absolute Change:** {difference_text}"
        )

    return "\n".join(lines)


# =========================================================
# 5. MAIN TRANSACTION RESPONSE DISPATCHER
# =========================================================

def generate_transaction_response(result, entities):

    intent = entities.get("intent")

    response_functions = {

        "check_transaction_transaction_filters":
            generate_transaction_filter_response,

        "total_expense_transcation":
            generate_total_expense_response,

        "monthly_comparison_transcation":
            generate_monthly_comparison_response
    }

    response_function = response_functions.get(intent)

    if response_function is None:

        return (
            "I'm sorry, I couldn't generate a response "
            f"for the transaction request: {intent}."
        )

    return response_function(
        result,
        entities
    )

#------------------------------------------------------------------------------------------------------

# response for financial_goals

def generate_financial_goal_response(result, entities):

    action = entities.get("goal_action", "details")
    goal_name = entities.get("goal_name")
    goal_scope = entities.get("goal_scope", "single")

    # =====================================================
    # 1. COMMON FORMATTING HELPERS
    # =====================================================

    def to_decimal(value):

        try:
            return Decimal(
                str(value if value is not None else 0)
            )

        except (InvalidOperation, ValueError, TypeError):
            return Decimal("0")

    def format_amount(value):

        return f"₹{to_decimal(value):,.2f}"

    def format_number(value):

        try:
            return f"{int(value or 0):,}"

        except (ValueError, TypeError, OverflowError):
            return "0"

    def format_percentage(value):

        if value is None:
            return "Not available"

        try:
            return f"{float(value):,.2f}%"

        except (ValueError, TypeError, OverflowError):
            return "Not available"

    def format_date(value):

        if value is None:
            return "Not available"

        if isinstance(value, (datetime, date)):
            return value.strftime("%d %B %Y")

        value = str(value).strip()

        date_formats = [
            "%Y-%m-%d",
            "%Y-%m-%d %H:%M:%S",
            "%d-%m-%Y",
            "%d/%m/%Y"
        ]

        for fmt in date_formats:

            try:
                return datetime.strptime(
                    value[:19],
                    fmt
                ).strftime("%d %B %Y")

            except ValueError:
                continue

        try:
            return datetime.fromisoformat(
                value
            ).strftime("%d %B %Y")

        except (ValueError, TypeError):
            return value

    # =====================================================
    # 2. FINANCIAL GOAL DATA HELPERS
    # =====================================================

    def get_goal_label(row):

        return str(
            row.get("goal_name") or "Financial Goal"
        ).strip()

    def get_target(row):

        return to_decimal(
            row.get("target_amount")
        )

    def get_saved(row):

        return to_decimal(
            row.get("current_amount")
        )

    def get_remaining(row):

        if row.get("remaining_amount") is not None:

            return max(
                to_decimal(row.get("remaining_amount")),
                Decimal("0")
            )

        return max(
            get_target(row) - get_saved(row),
            Decimal("0")
        )

    def get_progress(row):

        if row.get("progress_percentage") is not None:

            try:
                return float(
                    row.get("progress_percentage")
                )

            except (ValueError, TypeError, OverflowError):
                return None

        target = get_target(row)
        saved = get_saved(row)

        if target <= 0:
            return None

        return float(
            (saved / target) * Decimal("100")
        )

    def format_progress(row):

        return format_percentage(
            get_progress(row)
        )

    # =====================================================
    # 3. FINANCIAL GOAL STATUS
    # =====================================================

    def get_goal_status(row):

        target = get_target(row)
        saved = get_saved(row)

        if target <= 0:
            return "Target not set"

        if saved >= target:
            return "Target achieved"

        if saved > 0:
            return "In progress"

        return "Not started"

    # =====================================================
    # 4. FORMAT INDIVIDUAL GOAL
    # =====================================================

    def format_single_goal(row):

        name = get_goal_label(row)

        target = get_target(row)
        saved = get_saved(row)
        remaining = get_remaining(row)

        progress = get_progress(row)

        target_date = format_date(
            row.get("target_date")
        )

        status = get_goal_status(row)

        # -------------------------------------------------
        # TARGET AMOUNT
        # -------------------------------------------------

        if action == "target_amount":

            return (
                f"### 🎯 {name}\n\n"
                f"Your target amount is "
                f"**{format_amount(target)}**."
            )

        # -------------------------------------------------
        # CURRENT SAVINGS
        # -------------------------------------------------

        elif action == "saved_amount":

            return (
                f"### 💰 {name}\n\n"
                f"You have currently saved "
                f"**{format_amount(saved)}** "
                f"towards this goal."
            )

        # -------------------------------------------------
        # REMAINING AMOUNT
        # -------------------------------------------------

        elif action == "remaining_amount":

            if target > 0 and saved >= target:

                return (
                    f"### 🎉 {name}\n\n"
                    f"Congratulations! You have achieved "
                    f"your target of **{format_amount(target)}**."
                )

            return (
                f"### 🏦 {name}\n\n"
                f"- 🎯 **Target Amount:** {format_amount(target)}\n"
                f"- 💰 **Current Savings:** {format_amount(saved)}\n"
                f"- 🏦 **Remaining Amount:** **{format_amount(remaining)}**"
            )

        # -------------------------------------------------
        # TARGET DATE
        # -------------------------------------------------

        elif action == "target_date":

            return (
                f"### 📅 {name}\n\n"
                f"Your target completion date is "
                f"**{target_date}**."
            )

        # -------------------------------------------------
        # PROGRESS
        # -------------------------------------------------

        elif action == "progress":

            if progress is None:

                return (
                    f"### 📊 {name}\n\n"
                    "⚠️ I couldn't calculate your goal progress "
                    "because the target amount is zero or unavailable."
                )

            return (
                f"### 📊 {name}\n\n"
                f"**Your goal is {format_percentage(progress)} complete.**\n\n"
                f"- 🎯 **Target Amount:** {format_amount(target)}\n"
                f"- 💰 **Current Savings:** {format_amount(saved)}\n"
                f"- 🏦 **Remaining Amount:** {format_amount(remaining)}\n"
                f"- 🚦 **Status:** {status}"
            )

        # -------------------------------------------------
        # ON-TRACK INFORMATION
        # -------------------------------------------------

        elif action == "on_track":

            return (
                f"### 🚦 {name}\n\n"
                f"- 🎯 **Target Amount:** {format_amount(target)}\n"
                f"- 💰 **Current Savings:** {format_amount(saved)}\n"
                f"- 🏦 **Remaining Amount:** {format_amount(remaining)}\n"
                f"- 📊 **Progress:** {format_percentage(progress)}\n"
                f"- 📅 **Target Date:** {target_date}\n"
                f"- 🚦 **Current Status:** {status}\n\n"
                "⚠️ **On-track assessment:** A savings history "
                "or contribution schedule is needed to determine "
                "whether you are on track."
            )

        # -------------------------------------------------
        # COMPLETE GOAL DETAILS
        # -------------------------------------------------

        else:

            return (
                f"### 🏆 {name}\n\n"
                f"- 🆔 **Goal ID:** {row.get('goal_id', 'Not available')}\n"
                f"- 🎯 **Target Amount:** {format_amount(target)}\n"
                f"- 💰 **Current Savings:** {format_amount(saved)}\n"
                f"- 🏦 **Remaining Amount:** {format_amount(remaining)}\n"
                f"- 📊 **Progress:** {format_percentage(progress)}\n"
                f"- 📅 **Target Date:** {target_date}\n"
                f"- 🚦 **Status:** {status}"
            )

    # =====================================================
    # 5. EMPTY RESULT HANDLING
    # =====================================================

    if not result:

        if goal_name:

            return (
                f"🔍 I couldn't find a financial goal named "
                f"**{goal_name}**.\n\n"
                "Please check the goal name or ask me to "
                "show all your financial goals."
            )

        return (
            "### 💡 Financial Goals\n\n"
            "You haven't created any financial goals yet.\n\n"
            "You can start by setting a savings target, "
            "such as an emergency fund, a new car, or a "
            "home down payment."
        )

    # =====================================================
    # 6. FINANCIAL GOAL COUNT
    # =====================================================

    if action == "goal_count":

        count = result[0].get(
            "goal_count",
            0
        )

        return (
            "### 📌 Your Financial Goals\n\n"
            f"You currently have **{format_number(count)} "
            "financial goals**."
        )

    # =====================================================
    # 7. TOTAL TARGET AMOUNT
    # =====================================================

    if action == "total_target_amount":

        total = result[0].get(
            "total_target_amount",
            0
        )

        return (
            "### 🎯 Total Financial Goal Target\n\n"
            f"The combined target amount across all "
            f"your financial goals is **{format_amount(total)}**."
        )

    # =====================================================
    # 8. TOTAL SAVED AMOUNT
    # =====================================================

    if action == "total_saved_amount":

        total = result[0].get(
            "total_saved_amount",
            0
        )

        return (
            "### 💰 Total Savings\n\n"
            f"You have saved a total of "
            f"**{format_amount(total)}** "
            "across all your financial goals."
        )

    # =====================================================
    # 9. TOTAL REMAINING AMOUNT
    # =====================================================

    if action == "total_remaining_amount":

        total = result[0].get(
            "total_remaining_amount",
            0
        )

        return (
            "### 🏦 Remaining Savings Target\n\n"
            f"You need to save another "
            f"**{format_amount(total)}** "
            "to reach all your financial goals."
        )

    # =====================================================
    # 10. OVERALL FINANCIAL GOAL PROGRESS
    # =====================================================

    if (
        action == "progress"
        and "total_target_amount" in result[0]
    ):

        row = result[0]

        target = to_decimal(
            row.get("total_target_amount")
        )

        saved = to_decimal(
            row.get("total_saved_amount")
        )

        remaining = max(
            target - saved,
            Decimal("0")
        )

        percentage = row.get(
            "progress_percentage"
        )

        if percentage is None and target > 0:

            percentage = float(
                (saved / target) * Decimal("100")
            )

        if target <= 0:

            return (
                "⚠️ Your total financial goal target is "
                "zero or unavailable. Overall progress "
                "cannot be calculated."
            )

        return (
            "### 📊 Overall Financial Goal Progress\n\n"
            f"**You have completed {format_percentage(percentage)} "
            "of your combined savings targets.**\n\n"
            f"- 🎯 **Total Target:** {format_amount(target)}\n"
            f"- 💰 **Total Saved:** {format_amount(saved)}\n"
            f"- 🏦 **Total Remaining:** {format_amount(remaining)}"
        )

    # =====================================================
    # 11. ALL-GOAL FINANCIAL SUMMARY
    # =====================================================

    if action == "summary":

        total_target = sum(
            (get_target(row) for row in result),
            Decimal("0")
        )

        total_saved = sum(
            (get_saved(row) for row in result),
            Decimal("0")
        )

        total_remaining = sum(
            (get_remaining(row) for row in result),
            Decimal("0")
        )

        overall_progress = None

        if total_target > 0:

            overall_progress = float(
                (total_saved / total_target) * Decimal("100")
            )

        lines = [
            "### 🏆 Your Financial Goal Summary\n",
            f"📌 **Total Goals:** {format_number(len(result))}\n",
            "### 💵 Overall Savings Overview\n",
            f"- 🎯 **Total Target:** {format_amount(total_target)}",
            f"- 💰 **Total Saved:** {format_amount(total_saved)}",
            f"- 🏦 **Total Remaining:** {format_amount(total_remaining)}",
            f"- 📊 **Overall Progress:** {format_percentage(overall_progress)}",
            "",
            "### 📋 Goal-wise Breakdown"
        ]

        for index, row in enumerate(result, start=1):

            lines.extend([
                "",
                f"**{index}. 🎯 {get_goal_label(row)}**",
                f"- 💵 **Target:** {format_amount(get_target(row))}",
                f"- 💰 **Saved:** {format_amount(get_saved(row))}",
                f"- 🏦 **Remaining:** {format_amount(get_remaining(row))}",
                f"- 📊 **Progress:** {format_progress(row)}",
                f"- 📅 **Target Date:** {format_date(row.get('target_date'))}",
                f"- 🚦 **Status:** {get_goal_status(row)}"
            ])

        return "\n".join(lines)

    # =====================================================
    # 12. FINANCIAL GOAL RANKING
    # =====================================================

    ranking_actions = [
        "highest_target",
        "lowest_target",
        "most_saved",
        "least_saved",
        "nearest_deadline",
        "latest_deadline",
        "closest_to_completion",
        "furthest_from_target"
    ]

    if action in ranking_actions:

        row = result[0]

        ranking_labels = {
            "highest_target": "Highest Target",
            "lowest_target": "Lowest Target",
            "most_saved": "Most Saved",
            "least_saved": "Least Saved",
            "nearest_deadline": "Nearest Deadline",
            "latest_deadline": "Latest Deadline",
            "closest_to_completion": "Closest to Completion",
            "furthest_from_target": "Furthest from Target"
        }

        heading = ranking_labels.get(
            action,
            action.replace("_", " ").title()
        )

        return (
            f"### 🥇 {heading}\n\n"
            f"Your **{heading.lower()}** financial goal is "
            f"**{get_goal_label(row)}**.\n\n"
            f"- 🆔 **Goal ID:** {row.get('goal_id', 'Not available')}\n"
            f"- 🎯 **Target Amount:** {format_amount(get_target(row))}\n"
            f"- 💰 **Current Savings:** {format_amount(get_saved(row))}\n"
            f"- 🏦 **Remaining Amount:** {format_amount(get_remaining(row))}\n"
            f"- 📊 **Progress:** {format_progress(row)}\n"
            f"- 📅 **Target Date:** {format_date(row.get('target_date'))}\n"
            f"- 🚦 **Status:** {get_goal_status(row)}"
        )

    # =====================================================
    # 13. DISPLAY ALL MATCHING GOALS
    # =====================================================

    show_all = (
        goal_scope == "all"
        or not goal_name
        or len(result) > 1
    )

    if show_all:

        if goal_scope == "all" or not goal_name:

            heading = (
                "### 🏆 Your Financial Goals\n\n"
                f"I found **{format_number(len(result))} "
                "financial goals** in your account."
            )

        else:

            heading = (
                "### 🔍 Matching Financial Goals\n\n"
                f"I found **{format_number(len(result))} "
                f"matching goals** for **{goal_name}**."
            )

        lines = [
            heading,
            ""
        ]

        for index, row in enumerate(result, start=1):

            lines.extend([
                f"**{index}. 🎯 {get_goal_label(row)}**",
                f"- 💵 **Target:** {format_amount(get_target(row))}",
                f"- 💰 **Saved:** {format_amount(get_saved(row))}",
                f"- 🏦 **Remaining:** {format_amount(get_remaining(row))}",
                f"- 📊 **Progress:** {format_progress(row)}",
                f"- 📅 **Target Date:** {format_date(row.get('target_date'))}",
                f"- 🚦 **Status:** {get_goal_status(row)}",
                ""
            ])

        return "\n".join(lines).strip()

    # =====================================================
    # 14. SINGLE FINANCIAL GOAL RESPONSE
    # =====================================================

    return format_single_goal(result[0])

#----------------------------------------------------------------------------------------------------

# recent_transaction response

def generate_recent_transaction_response(result, entities):

    limit = entities.get("limit", 10)
    bank_name = entities.get("bank_name")
    account_type = entities.get("account_type")
    category = entities.get("category")
    transaction_type = entities.get("transaction_type")
    period = entities.get("period")

    # =====================================================
    # 1. COMMON FORMATTING FUNCTIONS
    # =====================================================

    def format_amount(value):

        try:
            amount = Decimal(str(value or 0))
            return f"₹{amount:,.2f}"

        except (InvalidOperation, ValueError, TypeError):
            return "₹0.00"

    def format_date(value):

        if value is None:
            return "Not available"

        if hasattr(value, "strftime"):
            return value.strftime("%d %b %Y")

        return str(value)

    def format_text(value):

        if value is None or str(value).strip() == "":
            return "Not available"

        return str(value).strip()

    def format_transaction_type(value):

        if not value:
            return "Not available"

        value = str(value).strip().lower()

        if value in ["debit", "expense"]:

            return "📉 Expense"

        elif value in ["credit", "income"]:

            return "📈 Income"

        return value.title()

    def get_amount_icon(value):

        if not value:
            return "💳"

        value = str(value).strip().lower()

        if value in ["debit", "expense"]:
            return "📤"

        elif value in ["credit", "income"]:
            return "📥"

        return "💳"

    # =====================================================
    # 2. HANDLE EMPTY RESULTS
    # =====================================================

    if not result:

        if category:

            return (
                "### 🔍 No Transactions Found\n\n"
                f"I couldn't find any recent transactions "
                f"under the **{category}** category."
            )

        if bank_name:

            return (
                "### 🏦 No Transactions Found\n\n"
                f"I couldn't find any recent transactions "
                f"for your **{bank_name}** account."
            )

        if account_type:

            return (
                "### 🏦 No Transactions Found\n\n"
                f"I couldn't find any recent transactions "
                f"for your **{account_type.title()}** account."
            )

        if period:

            return (
                "### 📅 No Transactions Found\n\n"
                "I couldn't find any transactions "
                "for the requested time period."
            )

        if transaction_type:

            return (
                "### 💳 No Transactions Found\n\n"
                f"I couldn't find any recent "
                f"**{transaction_type}** transactions."
            )

        return (
            "### 📭 No Recent Transactions\n\n"
            "You don't have any recent transactions "
            "in your account."
        )

    # =====================================================
    # 3. RESPONSE HEADING
    # =====================================================

    total = len(result)

    if category:

        heading = (
            f"### 📂 Recent {category.title()} Transactions"
        )

    elif bank_name:

        heading = (
            f"### 🏦 Recent Transactions - {bank_name}"
        )

    elif account_type:

        heading = (
            f"### 🏦 Recent {account_type.title()} Account Transactions"
        )

    elif transaction_type:

        heading = (
            f"### 💳 Recent {transaction_type.title()} Transactions"
        )

    elif period:

        heading = (
            "### 📅 Recent Transactions"
        )

    else:

        heading = (
            "### 💳 Your Recent Transactions"
        )

    # =====================================================
    # 4. TRANSACTION SUMMARY
    # =====================================================

    lines = [
        heading,
        "",
        f"📊 **Showing {total} transaction(s).**",
        ""
    ]

    # =====================================================
    # 5. GENERATE INDIVIDUAL TRANSACTION DETAILS
    # =====================================================

    for index, row in enumerate(result, start=1):

        transaction_id = format_text(
            row.get("transaction_id")
        )

        transaction_date = format_date(
            row.get("transaction_date")
        )

        merchant = format_text(
            row.get("merchant")
        )

        description = format_text(
            row.get("description")
        )

        category_name = format_text(
            row.get("category")
        )

        account_name = format_text(
            row.get("account_name")
        )

        payment_method = format_text(
            row.get("payment_method")
        )

        transaction_type_value = row.get(
            "transaction_type"
        )

        transaction_type_display = format_transaction_type(
            transaction_type_value
        )

        amount = format_amount(
            row.get("amount")
        )

        amount_icon = get_amount_icon(
            transaction_type_value
        )

        # -------------------------------------------------
        # TRANSACTION CARD CONTENT
        # -------------------------------------------------

        lines.extend([

            f"### {index}. 🧾 Transaction #{transaction_id}",

            f"- 📅 **Date:** {transaction_date}",

            f"- 🏪 **Merchant:** {merchant}",

            f"- 📝 **Description:** {description}",

            f"- 📂 **Category:** {category_name}",

            f"- 🏦 **Account:** {account_name}",

            f"- 🔄 **Transaction Type:** {transaction_type_display}",

            f"- {amount_icon} **Amount:** **{amount}**",

            f"- 💳 **Payment Method:** {payment_method}",

            ""
        ])

    # =====================================================
    # 6. FINAL RESPONSE
    # =====================================================

    return "\n".join(lines).strip()


#-------------------------------------------------------------------------------------------------------

# response related for check_income

def generate_total_income_response(result, entities):

    year_month = entities.get("year_month")
    period_type = entities.get("period_type", "all_time")

    # =====================================================
    # 1. COMMON FORMATTING HELPERS
    # =====================================================

    def to_decimal(value):

        try:
            return Decimal(str(value or 0))

        except (InvalidOperation, ValueError, TypeError):
            return Decimal("0")

    def format_amount(amount):

        return f"₹{to_decimal(amount):,.2f}"

    def format_number(value):

        try:
            return f"{int(value or 0):,}"

        except (ValueError, TypeError, OverflowError):
            return "0"

    def format_date(value):

        if value is None:
            return "Not available"

        if isinstance(value, (datetime, date)):
            return value.strftime("%d %B %Y")

        value = str(value).strip()

        date_formats = [
            "%Y-%m-%d",
            "%Y-%m-%d %H:%M:%S",
            "%d-%m-%Y",
            "%d/%m/%Y"
        ]

        for fmt in date_formats:

            try:
                return datetime.strptime(
                    value[:19], fmt
                ).strftime("%d %B %Y")

            except ValueError:
                continue

        return value

    # =====================================================
    # 2. FORMAT PERIOD
    # =====================================================

    def format_period():

        # -------------------------------------------------
        # Monthly period
        # -------------------------------------------------

        if year_month:

            if year_month == "this_month":
                return "this month"

            elif year_month == "last_month":
                return "last month"

            else:

                try:
                    return datetime.strptime(
                        year_month, "%Y-%m"
                    ).strftime("%B %Y")

                except ValueError:
                    return year_month.replace("_", " ")

        # -------------------------------------------------
        # Custom date range
        # -------------------------------------------------

        if period_type == "custom_range":

            start = entities.get("start_date")
            end = entities.get("end_date")

            if isinstance(end, datetime):
                end = end.date()

            # Preserve original exclusive-end handling
            if isinstance(end, date):
                end = end - timedelta(days=1)

            return (
                f"from {format_date(start)} "
                f"to {format_date(end)}"
            )

        # -------------------------------------------------
        # Specific date
        # -------------------------------------------------

        if period_type == "specific_date":

            return format_date(
                entities.get("start_date")
            )

        # -------------------------------------------------
        # Standard periods
        # -------------------------------------------------

        period_labels = {

            "all_time": "all time",

            "today": "today",
            "yesterday": "yesterday",

            "this_week": "this week",
            "last_week": "last week",

            "this_month": "this month",
            "last_month": "last month",

            "this_year": "this year",
            "last_year": "last year",

            "this_quarter": "this quarter",
            "last_quarter": "last quarter",

            "rolling_days": "the requested period",
            "rolling_hours": "the past 24 hours",

            "month_to_date": "month to date",
            "week_to_date": "week to date",
            "year_to_date": "year to date"
        }

        return period_labels.get(
            period_type,
            str(period_type).replace("_", " ")
        )

    # =====================================================
    # 3. HANDLE EMPTY RESULTS
    # =====================================================

    if not result:

        return (
            "### 📊 Income Summary\n\n"
            "I couldn't retrieve your income details. "
            "Please try again."
        )

    # =====================================================
    # 4. GET INCOME DETAILS
    # =====================================================

    row = result[0]

    total_income = to_decimal(
        row.get("total_income")
    )

    transaction_count = int(
        row.get("transaction_count") or 0
    )

    period_text = format_period()

    # =====================================================
    # 5. HANDLE NO INCOME TRANSACTIONS
    # =====================================================

    if transaction_count == 0:

        return (
            f"### 📭 No Income Transactions\n\n"
            f"You have no income transactions recorded "
            f"for **{period_text}**.\n\n"
            "💡 Your income summary will appear here "
            "when income transactions are available."
        )

    # =====================================================
    # 6. GENERATE INCOME SUMMARY
    # =====================================================

    response = (

        f"### 📈 Your Income Summary\n\n"

        f"Here is your income overview for **{period_text}**.\n\n"

        f"### 💰 Total Income\n\n"

        f"<text-placeholder>"
    )

    # Use Markdown-compatible output for Streamlit
    response = (
        f"### 📈 Your Income Summary\n\n"
        f"Here is your income overview for **{period_text}**.\n\n"
        f"### 💰 Total Income\n\n"
        f"**{format_amount(total_income)}**\n\n"
        f"### 📋 Transaction Details\n\n"
        f"- 📊 **Income Transactions:** {format_number(transaction_count)}\n"
        f"- 💵 **Total Income Received:** {format_amount(total_income)}\n"
    )

    # =====================================================
    # 7. OPTIONAL AVERAGE INCOME
    # =====================================================

    average_income = total_income / transaction_count

    response += (
        f"- 📌 **Average Income per Transaction:** "
        f"{format_amount(average_income)}\n"
    )

    # =====================================================
    # 8. FINAL RESPONSE
    # =====================================================

    response += (
        "\n🎉 That's your income summary for "
        f"**{period_text}**."
    )

    return response

#-----------------------------------------------------------------------------------------------------------

# response for total_saving intent

def generate_total_savings_response(result, entities):

    if not result:
        return "I couldn't retrieve your financial savings."

    row = result[0]

    total_saved = Decimal(str(row.get("total_saved") or 0))
    total_goals = int(row.get("total_goals") or 0)
    total_target = Decimal(str(row.get("total_target") or 0))

    savings_scope = entities.get("savings_scope", "all_goals")
    goal_name = entities.get("goal_name")

    def format_amount(amount):
        return f"₹{amount:,.2f}"

    # No matching goals
    if total_goals == 0:

        if savings_scope == "specific_goal":
            return (
                f"I couldn't find a financial goal matching "
                f"'{goal_name}'."
            )

        return "You don't have any financial goals recorded yet."

    # Specific goal response
    if savings_scope == "specific_goal":

        return (
            f"You have saved {format_amount(total_saved)} "
            f"toward your '{goal_name.title()}' goal.\n\n"
            f"Target amount: {format_amount(total_target)}"
        )

    # All goals response
    response = (
        f"Your total savings across all financial goals "
        f"is {format_amount(total_saved)}.\n\n"
        f"Total financial goals: {total_goals}\n"
        f"Combined target amount: {format_amount(total_target)}"
    )

    return response
#---------------------------------------------------------------------------------------------------

# # response for personal_information

# USER PROFILE RESPONSE GENERATOR

def generate_user_profile_response(result, entities):

    info_type = entities.get("info_type", "all")
    requested_fields = entities.get("requested_fields", [])

    # =====================================================
    # 1. FIELD LABELS AND ICONS
    # =====================================================

    field_details = {

        "account_holder": {
            "label": "Account Holder",
            "icon": "👤"
        },

        "username": {
            "label": "Username",
            "icon": "🪪"
        },

        "email": {
            "label": "Registered Email",
            "icon": "📧"
        },

        "city": {
            "label": "City",
            "icon": "📍"
        },

        "created_at": {
            "label": "Account Registration Date",
            "icon": "📅"
        }
    }

    # =====================================================
    # 2. HANDLE EMPTY RESULTS
    # =====================================================

    if not result:

        return (
            "### 🔍 Profile Not Found\n\n"
            "I couldn't find your user profile details. "
            "Please try again."
        )

    row = result[0]

    # =====================================================
    # 3. DETERMINE REQUESTED FIELDS
    # =====================================================

    if info_type == "all" or not requested_fields:

        requested_fields = [
            "account_holder",
            "username",
            "email",
            "city",
            "created_at"
        ]

    # Remove duplicate fields while preserving order
    requested_fields = list(dict.fromkeys(requested_fields))

    # =====================================================
    # 4. FORMAT PROFILE VALUES
    # =====================================================

    def format_value(field, value):

        if value is None or str(value).strip() == "":

            return "Not available"

        # ---------------------------------------------
        # Registration date
        # ---------------------------------------------

        if field == "created_at":

            if isinstance(value, (datetime, date)):

                return value.strftime("%d %B %Y")

            value = str(value).strip()

            date_formats = [
                "%Y-%m-%d",
                "%Y-%m-%d %H:%M:%S",
                "%d-%m-%Y",
                "%d/%m/%Y"
            ]

            for fmt in date_formats:

                try:

                    return datetime.strptime(
                        value[:19],
                        fmt
                    ).strftime("%d %B %Y")

                except ValueError:
                    continue

            try:

                return datetime.fromisoformat(
                    value
                ).strftime("%d %B %Y")

            except ValueError:

                return value

        return str(value).strip()

    # =====================================================
    # 5. BUILD PROFILE RESPONSE
    # =====================================================

    response_lines = [
        "### 👤 Your Profile Information",
        "",
        "Here are the profile details available in your account:",
        ""
    ]

    displayed_fields = 0

    for field in requested_fields:

        if field not in field_details:
            continue

        label = field_details[field]["label"]
        icon = field_details[field]["icon"]

        value = format_value(
            field,
            row.get(field)
        )

        response_lines.append(
            f"- {icon} **{label}:** {value}"
        )

        displayed_fields += 1

    # =====================================================
    # 6. HANDLE INVALID REQUESTED FIELDS
    # =====================================================

    if displayed_fields == 0:

        return (
            "### 🔍 Profile Information\n\n"
            "I couldn't identify which profile details "
            "you requested.\n\n"
            "You can ask me for your name, username, "
            "registered email, city, or registration date."
        )

    # =====================================================
    # 7. FINAL RESPONSE
    # =====================================================

    response_lines.extend([
        "",
        "🔐 Your profile information is displayed "
        "from your registered account details."
    ])

    return "\n".join(response_lines)

# -----------------------------------------------------------------------------------------

# CONVERSATION RESPONSE HANDLER

def generate_conversation_response(intent):


    CONVERSATION_RESPONSES = {

        "greeting": (
            "Hello! 👋 Welcome to FinBot. "
            "How can I help you with your finances today?"
        ),

        "goodbye": (
            "Goodbye! 👋 Thank you for using FinBot. "
            "Have a wonderful day!"
        ),

        "thanks": (
            "You're most welcome! 😊 "
            "I'm always happy to help you."
        ),

        "bot_identity": (
            "I'm FinBot, your personal banking and "
            "financial intelligence assistant. 🤖"
        ),

        "bot_capabilities": (
            "I can help you manage and understand your finances.\n\n"
            "💰 Check bank balances\n"
            "💳 View recent transactions\n"
            "📊 Monitor budgets and expenses\n"
            "🧾 Track bills and payments\n"
            "🎯 Manage financial goals\n\n"
            "Just ask me a question!"
        ),

        "bot_status": (
            "Yes! I'm online and ready to help you "
            "with your banking and financial questions. 😊"
        ),

        "general_conversation": (
            "I'm doing great, thank you for asking! 😊 "
            "How can I assist you with your finances today?"
        )

    }

    response = CONVERSATION_RESPONSES.get(intent)

    if response is None:
        response = (
            "I'm FinBot, your personal banking assistant. "
            "I can help with accounts, balances, transactions, budgets, "
            "bills, income, savings, and financial goals."
        )

    return response

