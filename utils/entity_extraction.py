import re
from datetime import datetime , date, timedelta
from decimal import Decimal, InvalidOperation

# extract entity for account

ACCOUNT_NAMES = [
    "PNB Savings Account",
    "HDFC Bank Savings Account",
    "IndusInd Bank Savings Account",
    "Kotak Mahindra Current Account",
    "Canara Bank Salary Account",
    "SBI Savings Account",
    "Union Bank Savings Account",
    "Axis Bank Current Account",
    "Axis Bank Salary Account",
    "Canara Bank Savings Account",
    "PNB Salary Account",
    "ICICI Bank Salary Account",
    "Canara Bank Current Account",
    "HDFC Bank Salary Account",
    "Union Bank Salary Account",
    "ICICI Bank Current Account",
    "IndusInd Bank Salary Account",
    "Kotak Mahindra Salary Account",
    "Kotak Mahindra Savings Account",
    "ICICI Bank Savings Account",
    "Union Bank Current Account",
    "Bank of Baroda Salary Account",
    "Bank of Baroda Current Account",
    "HDFC Bank Current Account",
    "PNB Current Account",
    "Bank of Baroda Savings Account",
    "SBI Current Account",
    "SBI Salary Account",
    "Axis Bank Savings Account",
    "IndusInd Bank Current Account",
]

BANK_ALIASES = {
    "indusind bank": [
        "indusind bank",
        "indusind"
    ],
    "hdfc bank": [
        "hdfc bank",
        "hdfc"
    ],
    "icici bank": [
        "icici bank",
        "icici"
    ],
    "axis bank": [
        "axis bank",
        "axis"
    ],
    "canara bank": [
        "canara bank",
        "canara"
    ],
    "kotak mahindra bank": [
        "kotak mahindra bank",
        "kotak mahindra",
        "kotak"
    ],
    "union bank": [
        "union bank",
        "union"
    ],
    "punjab national bank": [
        "punjab national bank",
        "pnb"
    ],
    "state bank of india": [
        "state bank of india",
        "sbi"
    ],
    "bank of baroda": [
        "bank of baroda",
        "bob"
    ]
    
}

CATEGORY_ALIASES = {
    "food": ["food", "food and dining", "food & dining", "dining", "groceries", "grocery"],
    "other": ["other", "others", "miscellaneous"],
    "travel": ["travel", "travelling", "transportation"],
    "utilities": ["utilities"],
    "utility": ["utility"],
    "healthcare": ["healthcare", "health care", "medical"],
    "transport": ["transport", "transportation"],
    "shopping": ["shopping"],
    "entertainment": ["entertainment"],
    "education": ["education", "educational"],
    "insurance" : ["insurance", "Insurance", "Insur"],
    "rent": ["rent", "housing"],
    "salary": ["salary"],
    "investment": ["investment"],
}

ACCOUNT_TYPE_ALIASES = {
    "savings": ["savings", "saving", "savings account", "saving account"],
    "current": ["current", "current account"],
    "salary": ["salary", "salary account"]
}


BILL_ALIASES = {
    "mobile bill": ["mobile bill", "mobile"],
    "internet bill": ["internet bill", "internet"],
    "home rent": ["home rent", "rent"],
    "health insurance": ["health insurance"],
    "netflix subscription": ["netflix subscription", "netflix"],
    "education emi": ["education emi", "education loan emi"],
    "electricity bill": ["electricity ","electricity bill","litbill"],
    "vehicle Insurance": ["vechical insurance","car insurance",]
}

STATUS_ALIASES = {
    "paid": ["paid", "payed", "settled", "completed"],
    "pending": ["pending", "unpaid", "not paid"],
    "overdue": ["overdue", "past due", "late payment"]
}


PAYMENT_METHOD_ALIASES = {
    "net banking": ["net banking", "netbanking"],
    "debit card": ["debit card"],
    "credit card": ["credit card"],
    "bank transfer": ["bank transfer"],
    "upi": ["upi"],
    "neft": ["neft"],
    "cash": ["cash"],
    "unknown" : ["unknown"]
}

MERCHANTS = [
    "apollo pharmacy", "internet provider", "reliance trend",
    "online payment", "employer salary", "diagnostic center",
    "health insurance", "vehicle insurance", "house rent",
    "hotel booking", "local merchant", "local store",
    "local restaurant", "training institute", "grocery store",
    "medical store", "book store", "gaming store", "fixed deposit",
    "hp petrol pump", "indian oil", "air india", "cafe coffee",
    "pvr cinema", "bookmyshow", "makemytrip", "amazon",
    "flipkart", "netflix", "spotify", "swiggy", "zomato",
    "uber", "ola", "irctc", "lic", "jio", "airtel",
    "indigo", "myntra", "coursera", "udemy", "pharmeasy",
    "msedcl", "reliance", "metro", "hospital", "vi", "sip",
    "mutual fund", "online course", "miscellaneous", "netflix"
]

CATEGORY_LIKE_MERCHANTS = {
    "miscellaneous",
    "salary",
    "rent",
    "insurance",
    "investment",
    "shopping",
    "transport",
    "travel",
    "food",
    "education",
    "entertainment",
    "utility",
    "utilities",
    "healthcare",
    "health care",
    ""
}

GOAL_ALIASES = {
    "Car Purchase": [
        "car purchase",
        "buying a car",
        "purchase a car",
        "car",
    ],
    "Education": [
        "education",
        "educational",
        "studies",
        "college",
        "tuition",
    ],
    "Emergency Fund": [
        "emergency fund",
        "emergency savings",
        "emergency",
    ],
    "Home Down Payment": [
        "home down payment",
        "house down payment",
        "down payment",
        "home purchase",
    ],
    "New Laptop": [
        "new laptop",
        "laptop",
        "computer purchase",
    ],
    "Vacation": [
        "vacation",
        "holiday",
        "trip",
    ],
    "Unknown": [
        "unknown",
    ],
}

MONTHS = {
    "jan": 1, "january": 1,
    "feb": 2, "february": 2,
    "mar": 3, "march": 3,
    "apr": 4, "april": 4,
    "may": 5,
    "jun": 6, "june": 6,
    "jul": 7, "july": 7,
    "aug": 8, "august": 8,
    "sep": 9, "sept": 9, "september": 9,
    "oct": 10, "october": 10,
    "nov": 11, "november": 11,
    "dec": 12, "december": 12,
}

BILL_NAMES = [
    "netflix subscription",
    "vehicle insurance",
    "health insurance",
    "internet bill",
    "electricity bill",
    "mobile bill",
    "home rent",
    "education emi",
    "unknown bill",
]

# ---------------------------------------------------------------------------------------------------

# extract entity for account_list/account_type/account_name


import re

BANK_ALIASES = {
    "PNB": ["pnb", "punjab national bank"],
    "HDFC Bank": ["hdfc", "hdfc bank"],
    "IndusInd Bank": ["indusind", "indusind bank"],
    "Kotak Mahindra": ["kotak mahindra", "kotak"],
    "Canara Bank": ["canara", "canara bank"],
    "SBI": ["sbi", "state bank of india"],
    "Union Bank": ["union bank"],
    "Axis Bank": ["axis", "axis bank"],
    "ICICI Bank": ["icici", "icici bank"],
    "Bank of Baroda": ["bank of baroda", "bob"]
}


def extract_account_entities(message, intent):

    text = re.sub(r"\s+", " ", message.lower().strip())

    entities = {
        "bank_name": None,
        "account_type": None,
        "account_name": None,
        "account_position": None,
        "count": None,
        "query_type": "list"
    }

    # ---------------------------------------
    # 1. Extract account type
    # ---------------------------------------

    type_match = re.search(
        r"\b(savings?|salary|current)\s+accounts?\b"
        r"|\b(savings?|salary|current)\b",
        text
    )

    if type_match:

        account_type = next(
            (group for group in type_match.groups() if group),
            None
        )

        if account_type:
            entities["account_type"] = (
                "savings"
                if account_type in ["saving", "savings"]
                else account_type
            )

    # ---------------------------------------
    # 2. Extract bank name
    # ---------------------------------------

    for bank, aliases in BANK_ALIASES.items():

        for alias in sorted(aliases, key=len, reverse=True):

            pattern = (
                r"(?<!\w)" +
                re.escape(alias) +
                r"(?!\w)"
            )

            if re.search(pattern, text):
                entities["bank_name"] = bank
                break

        if entities["bank_name"]:
            break

    # ---------------------------------------
    # 3. Extract complete account name
    # ---------------------------------------

    for account in sorted(ACCOUNT_NAMES, key=len, reverse=True):

        pattern_text = account.lower()

        # Support saving and savings
        pattern_text = re.sub(
            r"\bsavings\b",
            r"savings?",
            pattern_text
        )

        # Flexible spaces
        pattern_text = re.sub(
            r"\s+",
            r"\\s+",
            pattern_text
        )

        pattern = r"(?<!\w)" + pattern_text + r"(?!\w)"

        if re.search(pattern, text):

            entities["account_name"] = account

            # Extract canonical bank name
            for bank, aliases in BANK_ALIASES.items():

                if any(
                    re.search(
                        r"(?<!\w)" + re.escape(alias) + r"(?!\w)",
                        account.lower()
                    )
                    for alias in aliases
                ):
                    entities["bank_name"] = bank
                    break

            # Extract canonical account type
            match = re.search(
                r"\b(savings|salary|current)\s+account\b",
                account.lower()
            )

            if match:
                entities["account_type"] = match.group(1)

            break

    # ---------------------------------------
    # 4. Extract account position
    # Example: current account 1
    # ---------------------------------------

    position_match = re.search(
        r"\b(?:saving|savings|salary|current)"
        r"\s+accounts?\s+(\d+)\b",
        text
    )

    if position_match:
        entities["account_position"] = int(
            position_match.group(1)
        )

    # ---------------------------------------
    # 5. Identify count or list query
    # ---------------------------------------

    if re.search(
        r"\b(how many|count|number of)\b",
        text
    ):
        entities["query_type"] = "count"
        entities["count"] = "all"

    elif re.search(r"\b(all|every)\b", text):
        entities["count"] = "all"

    else:

        quantity_match = re.search(
            r"\b(?:show|list|display|give me|top)"
            r"\s+(\d+)\s+(?:bank\s+)?accounts?\b",
            text
        )

        if quantity_match:
            entities["count"] = int(quantity_match.group(1))

    # ---------------------------------------
    # 6. Intent-specific cleanup
    # ---------------------------------------

    if intent == "list_accounts":

        entities["account_name"] = None
        entities["account_position"] = None

    elif intent == "account_type":

        entities["account_name"] = None
        entities["account_position"] = None

    elif intent == "account_name":

        # Keep specific account information
        pass

    else:
        raise ValueError(f"Unsupported intent: {intent}")

    return {
        key: value
        for key, value in entities.items()
        if value is not None
    }

# ---------------------------------------------------------------------------------------------------

# entity extraction for budget_remmining / budget_checking /total_budget


def extract_budget_entities(message, intent):

    if not isinstance(message, str) or not message.strip():
        raise ValueError("message must be a non-empty string.")

    allowed_intents = [
        "check_budget",
        "budget_remaining",
        "total_budget"
    ]

    if intent not in allowed_intents:
        raise ValueError(f"Unsupported budget intent: {intent}")

    text = re.sub(r"\s+", " ", message.lower()).strip()

    entities = {
        "category": None,
        "year_month": None,
        "period": None,
        "year": None,
        "budget_action": None
    }

    # ---------------------------------------
    # 1. Extract budget category
    # ---------------------------------------

    for category, aliases in CATEGORY_ALIASES.items():

        alias_pattern = "|".join(
            re.escape(alias)
            for alias in sorted(aliases, key=len, reverse=True)
        )

        pattern = rf"(?<!\w)(?:{alias_pattern})(?!\w)"

        if re.search(pattern, text):
            entities["category"] = category
            break

    # ---------------------------------------
    # 2. Extract numeric year-month
    # Supports 202601, 2026-01, 2026/01
    # ---------------------------------------

    numeric_month_match = re.search(
        r"(?<!\d)(?:(20\d{2})[-/]?(0[1-9]|1[0-2])|"
        r"(0[1-9]|1[0-2])[-/]?(20\d{2}))(?!\d)",
        text
    )

    if numeric_month_match:

        if numeric_month_match.group(1):
            year = int(numeric_month_match.group(1))
            month = int(numeric_month_match.group(2))

        else:
            month = int(numeric_month_match.group(3))
            year = int(numeric_month_match.group(4))

        entities["year_month"] = f"{year:04d}-{month:02d}"

    else:

        # ---------------------------------------
        # 3. Extract named month and year
        # ---------------------------------------

        month_pattern = "|".join(
            re.escape(month)
            for month in sorted(
                MONTHS.keys(),
                key=len,
                reverse=True
            )
        )

        named_month_match = re.search(
            rf"\b({month_pattern})\.?\s+(20\d{{2}})\b",
            text
        )

        if named_month_match:

            month_name = named_month_match.group(1)
            year = int(named_month_match.group(2))
            month = MONTHS[month_name]

            entities["year_month"] = (
                f"{year:04d}-{month:02d}"
            )

        else:

            # ---------------------------------------
            # 4. Relative month
            # ---------------------------------------

            if re.search(
                r"\b(this month|current month)\b",
                text
            ):
                entities["period"] = "this_month"

            elif re.search(
                r"\b(last month|previous month)\b",
                text
            ):
                entities["period"] = "last_month"

            elif re.search(
                r"\b(next month)\b",
                text
            ):
                entities["period"] = "next_month"

    # ---------------------------------------
    # 5. Extract year-only
    # ---------------------------------------

    if entities["year_month"] is None:

        year_match = re.search(
            r"(?<!\d)(20\d{2})(?!\d)",
            text
        )

        if year_match:
            entities["year"] = int(year_match.group(1))

    # ---------------------------------------
    # 6. Identify budget action
    # ---------------------------------------

    # Annual total budget
    if (
        intent == "total_budget"
        or (
            entities["year"] is not None
            and re.search(
                r"\b(sum|total|annual|yearly|"
                r"monthly budgets|budgets for the year)\b",
                text
            )
        )
    ):

        entities["budget_action"] = "total"

    # Budget exceeded
    elif re.search(
        r"\b(exceed|exceeded|exceeding|overspent|"
        r"over budget)\b",
        text
    ):

        entities["budget_action"] = "exceeded"

    # Budget status
    elif re.search(
        r"\b(within budget|under budget|"
        r"budget status|compare|comparison)\b",
        text
    ):

        entities["budget_action"] = "status"

    # Remaining budget
    elif re.search(
        r"\b(remaining|leftover|unspent|left|"
        r"still spend|remaining limit)\b",
        text
    ):

        entities["budget_action"] = "remaining"

    # Budget limit
    elif re.search(
        r"\b(spending limit|budget limit|"
        r"budget for|budget amount|"
        r"how much did i allocate|"
        r"what was my spending limit)\b",
        text
    ):

        entities["budget_action"] = "limit"

    else:

        if intent == "budget_remaining":
            entities["budget_action"] = "remaining"

        else:
            entities["budget_action"] = "status"

    # ---------------------------------------
    # 7. Force remaining action
    # ---------------------------------------

    if intent == "budget_remaining":
        entities["budget_action"] = "remaining"

    # ---------------------------------------
    # 8. Default monthly period
    # ---------------------------------------

    if (
        intent != "total_budget"
        and entities["year_month"] is None
        and entities["period"] is None
    ):

        entities["period"] = "this_month"

    # ---------------------------------------
    # 9. Validate category for monthly query
    # ---------------------------------------

    if intent != "total_budget" and not entities["category"]:

        raise ValueError(
            "Please specify a valid budget category."
        )

    # ---------------------------------------
    # 10. Validate yearly query
    # ---------------------------------------

    if intent == "total_budget" and entities["year"] is None:

        raise ValueError(
            "Please specify a year for total budget."
        )

    return {
        key: value
        for key, value in entities.items()
        if value is not None
    }


# ---------------------------------------------------------------------------------------------------

# entity extraction for category_expense / category_expense_transaction / spending_category / yearly_category_spending

def extract_category_expense_entities(message, intent=None):

    text = message.lower().strip()

    today = date.today()
    now = datetime.now()

    entities = {
        "category": None,
        "year_month": None,
        "year": None,
        "period_type": "all_time",
        "start_date": None,
        "end_date": None,
        "transaction_type": "debit",
        "aggregation": "sum",
        "query_type": "transactions" if intent == "category_expense_transaction" else "summary",
        "sort_by": "transaction_date_desc",
        "limit": None
    }

    # =====================================================
    # 1. CATEGORY EXTRACTION
    # =====================================================

    category_aliases = {
        "Food": [
            "food", "foods", "grocery", "groceries", "dining"
        ],
        "Transport": [
            "transport", "transportation", "commute"
        ],
        "Utilities": [
            "utility", "utilities"
        ],
        "Healthcare": [
            "healthcare", "health care", "medical", "medicine"
        ],
        "Insurance": [
            "insurance"
        ],
        "Education": [
            "education", "educational"
        ],
        "Rent": [
            "rent", "rental"
        ],
        "Shopping": [
            "shopping", "shop"
        ],
        "Entertainment": [
            "entertainment", "recreation"
        ],
        "Travel": [
            "travel", "travelling", "trip", "trips"
        ],
        "Investment": [
            "investment", "investments"
        ],
        "Other": [
            "other", "others", "miscellaneous"
        ],
        "Salary": [
            "salary", "salaries"
        ]
    }

    # Match longer aliases first
    alias_lookup = []

    for canonical_category, aliases in category_aliases.items():
        for alias in aliases:
            alias_lookup.append((alias, canonical_category))

    alias_lookup.sort(key=lambda item: len(item[0]), reverse=True)

    for alias, canonical_category in alias_lookup:

        pattern = r"\b" + re.escape(alias) + r"\b"

        if re.search(pattern, text):
            entities["category"] = canonical_category
            break

    # =====================================================
    # 2. CUSTOM DATE RANGE
    # Examples:
    # between 20261001 and 20261031
    # from 2026-10-01 to 2026-10-31
    # =====================================================

    date_pattern = (
        r"(\d{8}|\d{4}-\d{2}-\d{2})"
        r"\s+(?:to|and|through|until)\s+"
        r"(\d{8}|\d{4}-\d{2}-\d{2})"
    )

    range_match = re.search(date_pattern, text)

    def parse_date(value):

        if len(value) == 8:
            return datetime.strptime(value, "%Y%m%d").date()

        return datetime.strptime(value, "%Y-%m-%d").date()

    if range_match:

        start = parse_date(range_match.group(1))
        end = parse_date(range_match.group(2))

        if start > end:
            raise ValueError("Start date cannot be after end date.")

        entities["period_type"] = "custom_range"
        entities["start_date"] = datetime.combine(start, datetime.min.time())
        entities["end_date"] = datetime.combine(
            end + timedelta(days=1),
            datetime.min.time()
        )

        return entities

    # =====================================================
    # 3. SPECIFIC MONTH
    # Examples:
    # 202607
    # 2026-07
    # July 2026
    # =====================================================

    month_match = re.search(
        r"\b(20\d{2})(0[1-9]|1[0-2])\b",
        text
    )

    if not month_match:

        month_match = re.search(
            r"\b(20\d{2})[-/](0[1-9]|1[0-2])\b",
            text
        )

    if month_match:

        year = int(month_match.group(1))
        month = int(month_match.group(2))

        start = date(year, month, 1)

        if month == 12:
            end = date(year + 1, 1, 1)
        else:
            end = date(year, month + 1, 1)

        entities["year_month"] = f"{year:04d}-{month:02d}"
        entities["period_type"] = "month"
        entities["start_date"] = datetime.combine(
            start, datetime.min.time()
        )
        entities["end_date"] = datetime.combine(
            end, datetime.min.time()
        )

        return entities

    # Month names
    month_names = {
        "january": 1, "jan": 1,
        "february": 2, "feb": 2,
        "march": 3, "mar": 3,
        "april": 4, "apr": 4,
        "may": 5,
        "june": 6, "jun": 6,
        "july": 7, "jul": 7,
        "august": 8, "aug": 8,
        "september": 9, "sep": 9,
        "october": 10, "oct": 10,
        "november": 11, "nov": 11,
        "december": 12, "dec": 12
    }

    month_name_pattern = (
        r"\b(" + "|".join(month_names.keys()) +
        r")\s+(20\d{2})\b"
    )

    month_name_match = re.search(month_name_pattern, text)

    if month_name_match:

        month = month_names[month_name_match.group(1)]
        year = int(month_name_match.group(2))

        start = date(year, month, 1)

        if month == 12:
            end = date(year + 1, 1, 1)
        else:
            end = date(year, month + 1, 1)

        entities["year_month"] = f"{year:04d}-{month:02d}"
        entities["period_type"] = "month"
        entities["start_date"] = datetime.combine(
            start, datetime.min.time()
        )
        entities["end_date"] = datetime.combine(
            end, datetime.min.time()
        )

        return entities

    # =====================================================
    # 4. EXPLICIT YEAR
    # Mainly for yearly_category_expense
    # =====================================================

    if intent == "yearly_category_expense":

        year_match = re.search(r"\b(19\d{2}|20\d{2})\b", text)

        if year_match:

            year = int(year_match.group(1))

            entities["year"] = year
            entities["period_type"] = "year"

            entities["start_date"] = datetime(year, 1, 1)
            entities["end_date"] = datetime(year + 1, 1, 1)

            return entities

    # =====================================================
    # 5. RELATIVE DATE PERIODS
    # =====================================================

    def set_date_range(period_type, start, end):

        entities["period_type"] = period_type
        entities["start_date"] = start
        entities["end_date"] = end

    today_start = datetime.combine(today, datetime.min.time())
    tomorrow_start = today_start + timedelta(days=1)

    # Today
    if re.search(r"\btoday\b", text):

        set_date_range(
            "today",
            today_start,
            tomorrow_start
        )

    # Yesterday
    elif re.search(r"\byesterday\b", text):

        start = today_start - timedelta(days=1)

        set_date_range(
            "yesterday",
            start,
            today_start
        )

    # Past 24 hours
    elif re.search(
        r"\b(past|last)\s+24\s+hours?\b",
        text
    ):

        set_date_range(
            "rolling_hours",
            now - timedelta(hours=24),
            now
        )

    # Last N days / past N days
    elif re.search(
        r"\b(last|past)\s+(\d+)\s+days?\b",
        text
    ):

        match = re.search(
            r"\b(last|past)\s+(\d+)\s+days?\b",
            text
        )

        days = int(match.group(2))

        set_date_range(
            "rolling_days",
            now - timedelta(days=days),
            now
        )

    # This week
    elif re.search(r"\bthis week\b", text):

        start = today_start - timedelta(days=today.weekday())

        set_date_range(
            "this_week",
            start,
            now
        )

    # Last week
    elif re.search(r"\blast week\b", text):

        this_week_start = today_start - timedelta(days=today.weekday())
        last_week_start = this_week_start - timedelta(days=7)

        set_date_range(
            "last_week",
            last_week_start,
            this_week_start
        )

    # Week to date
    elif re.search(r"\bweek to date\b", text):

        start = today_start - timedelta(days=today.weekday())

        set_date_range(
            "week_to_date",
            start,
            now
        )

    # This month
    elif re.search(r"\bthis month\b", text):

        start = today.replace(day=1)

        set_date_range(
            "this_month",
            datetime.combine(start, datetime.min.time()),
            now
        )

    # Last month
    elif re.search(r"\blast month\b", text):

        first_this_month = today.replace(day=1)

        last_month_end = first_this_month
        last_month_start = (
            first_this_month.replace(day=1) -
            timedelta(days=1)
        ).replace(day=1)

        set_date_range(
            "last_month",
            datetime.combine(last_month_start, datetime.min.time()),
            datetime.combine(last_month_end, datetime.min.time())
        )

    # Month to date
    elif re.search(r"\bmonth to date\b", text):

        start = today.replace(day=1)

        set_date_range(
            "month_to_date",
            datetime.combine(start, datetime.min.time()),
            now
        )

    # This year
    elif re.search(r"\bthis year\b", text):

        start = datetime(today.year, 1, 1)

        set_date_range(
            "this_year",
            start,
            now
        )

    # Last year
    elif re.search(r"\blast year\b", text):

        set_date_range(
            "last_year",
            datetime(today.year - 1, 1, 1),
            datetime(today.year, 1, 1)
        )

    # Year to date
    elif re.search(r"\byear to date\b", text):

        set_date_range(
            "year_to_date",
            datetime(today.year, 1, 1),
            now
        )

    # This quarter
    elif re.search(r"\bthis quarter\b", text):

        quarter = ((today.month - 1) // 3) + 1
        start_month = (quarter - 1) * 3 + 1

        start = datetime(today.year, start_month, 1)

        set_date_range(
            "this_quarter",
            start,
            now
        )

    # Last quarter
    elif re.search(r"\blast quarter\b", text):

        quarter = ((today.month - 1) // 3) + 1

        if quarter == 1:
            start = datetime(today.year - 1, 10, 1)
            end = datetime(today.year, 1, 1)
        else:
            start_month = (quarter - 2) * 3 + 1

            start = datetime(today.year, start_month, 1)
            end = datetime(today.year, start_month + 3, 1)

        set_date_range(
            "last_quarter",
            start,
            end
        )

    # Past week = rolling 7 days
    elif re.search(r"\bpast week\b", text):

        set_date_range(
            "rolling_days",
            now - timedelta(days=7),
            now
        )

    # Past month = rolling 30 days
    elif re.search(r"\bpast month\b", text):

        set_date_range(
            "rolling_days",
            now - timedelta(days=30),
            now
        )

    # Recently = rolling 30 days (configurable default)
    elif re.search(r"\brecently\b|\brecent\b", text):

        set_date_range(
            "rolling_days",
            now - timedelta(days=30),
            now
        )

    return entities

# ---------------------------------------------------------------------------------------------------

# entity extraction for check_balance intent

def extract_bank_name(text):

    text = text.lower().strip()

    aliases = []

    for bank_name, names in BANK_ALIASES.items():

        for alias in names:
            aliases.append((alias, bank_name))

    # Match longer bank names first
    aliases.sort(key=lambda item: len(item[0]), reverse=True)

    for alias, bank_name in aliases:

        pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

        if re.search(pattern, text):
            return bank_name

    return None

def extract_account_type(text):
    
    text = text.lower()

    for account_type, aliases in ACCOUNT_TYPE_ALIASES.items():
        for alias in aliases:
            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, text):
                return account_type

    return None


def extract_account_id(text):
    
    text = text.lower()

    patterns = [
        r"\baccount\s*(?:id|number|no\.?)?\s*#?\s*(\d+)\b",
        r"\b(?:saving|savings|current|salary)\s+(?:account\s+)?#?(\d+)\b",
    ]

    for pattern in patterns:
        match = re.search(pattern, text)

        if match:
            return int(match.group(1))

    return None


def extract_balance_entities(message, intent):
   
    if not isinstance(message, str) or not message.strip():
        raise ValueError("User query must be a non-empty string.")

    message_lower = message.lower().strip()

    entities = {
        "bank_name": None,
        "account_type": None,
        "account_id": None,
        "balance_scope": None,
    }

    if intent == "check_balance":

        entities["bank_name"] = extract_bank_name(message_lower)
        entities["account_type"] = extract_account_type(message_lower)
        entities["account_id"] = extract_account_id(message_lower)

        if entities["account_id"] is not None:
            entities["balance_scope"] = "single"

        elif (
            entities["bank_name"]
            or entities["account_type"]
        ):
            entities["balance_scope"] = "matching"

        else:
            # No account filter: list all accounts for this user.
            entities["balance_scope"] = "matching"

    elif intent == "total_balance":

        entities["balance_scope"] = "total"

    else:
        raise ValueError(f"Unsupported balance intent: {intent}")

    return entities

# ---------------------------------------------------------------------------------------------------

# entity extraction for check_bill

def extract_bill_id(text):

    patterns = [
        r"\bbill\s*(?:id|number|no\.?)\s*#?\s*(\d+)\b",
        r"\bbill\s*#\s*(\d+)\b"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return int(match.group(1))

    return None


def extract_bill_name(text):

    aliases = []

    for canonical_name, names in BILL_ALIASES.items():
        for alias in names:
            aliases.append((alias, canonical_name))

    # Match longer aliases first.
    aliases.sort(key=lambda x: len(x[0]), reverse=True)

    for alias, canonical_name in aliases:

        pattern = (
            r"(?<!\w)"
            + re.escape(alias)
            + r"(?!\w)"
        )

        if re.search(pattern, text, re.IGNORECASE):
            return canonical_name

    return None


def extract_bill_category(text):

    aliases = []

    for category, names in CATEGORY_ALIASES.items():
        for alias in names:
            aliases.append((alias, category))

    aliases.sort(key=lambda x: len(x[0]), reverse=True)

    for alias, category in aliases:

        pattern = (
            r"(?<!\w)"
            + re.escape(alias)
            + r"(?!\w)"
        )

        if re.search(pattern, text, re.IGNORECASE):
            return category

    return None


def extract_bill_due_date(text):

    patterns = [
        r"\b20\d{2}-\d{1,2}-\d{1,2}\b",
        r"\b\d{1,2}[-/]\d{1,2}[-/]20\d{2}\b",
        r"\b\d{1,2}[-/][A-Za-z]+[-/]20\d{2}\b",
        r"\b\d{8}\b"
    ]

    date_formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%d-%B-%Y",
        "%d/%B/%Y",
        "%d-%b-%Y",
        "%d/%b/%Y",
        "%Y%m%d",
        "%d%m%Y"
    ]

    for pattern in patterns:

        match = re.search(pattern, text, re.IGNORECASE)

        if not match:
            continue

        raw_date = match.group(0)

        for date_format in date_formats:

            try:
                parsed_date = datetime.strptime(
                    raw_date,
                    date_format
                )

                return (
                    parsed_date.strftime("%Y-%m-%d"),
                    match.span()
                )

            except ValueError:
                continue

        raise ValueError(f"Invalid due date: {raw_date}")

    return None, None


def extract_bill_amount(text):

    patterns = [
        r"\bamount\s*(?:of\s*)?(?:is\s*)?(?:₹|rs\.?\s*)?"
        r"(\d+(?:,\d{3})*(?:\.\d{1,2})?)\b",

        r"\bamounting\s+to\s*(?:₹|rs\.?\s*)?"
        r"(\d+(?:,\d{3})*(?:\.\d{1,2})?)\b",

        r"(?:₹|rs\.?\s*)"
        r"(\d+(?:,\d{3})*(?:\.\d{1,2})?)\b"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE
        )

        if match:
            return float(match.group(1).replace(",", ""))

    return None


def extract_bill_statuses(text):

    found = []

    # Handle unpaid/outstanding as both pending and overdue.
    if re.search(
        r"\b(unpaid|outstanding|need to pay|still owe)\b",
        text,
        re.IGNORECASE
    ):
        return ["pending", "overdue"]

    for status, aliases in STATUS_ALIASES.items():

        for alias in aliases:

            pattern = (
                r"(?<!\w)"
                + re.escape(alias)
                + r"(?!\w)"
            )

            if re.search(pattern, text, re.IGNORECASE):
                found.append(status)
                break

    # "Not paid" should not be interpreted as paid.
    if re.search(r"\bnot\s+paid\b", text, re.IGNORECASE):
        found = [
            status for status in found
            if status != "paid"
        ]

    return list(dict.fromkeys(found))


def extract_bill_date_filter(text):

    if re.search(
        r"\b(?:overdue|past due|late payment)\b",
        text,
        re.IGNORECASE
    ) and re.search(r"\bupcoming\b", text, re.IGNORECASE):

        return "upcoming_and_overdue"

    if re.search(
        r"\b(?:overdue|past due|late payment)\b",
        text,
        re.IGNORECASE
    ):
        return "overdue"

    if re.search(
        r"\b(?:due soon|due shortly)\b",
        text,
        re.IGNORECASE
    ):
        return "due_soon"

    if re.search(r"\bupcoming\b", text, re.IGNORECASE):
        return "upcoming"

    if re.search(r"\bthis week\b", text, re.IGNORECASE):
        return "this_week"

    if re.search(
        r"\b(?:due today|today)\b",
        text,
        re.IGNORECASE
    ):
        return "today"

    return None


def extract_bill_entities(user_query, intent=None):

    if not isinstance(user_query, str) or not user_query.strip():
        raise ValueError("User query must be a non-empty string.")

    query = user_query.lower().strip()

    entities = {
        "bill_id": None,
        "bill_name": None,
        "category": None,
        "amount": None,
        "due_date": None,
        "bill_status": [],
        "date_filter": None,
        "query_type": "list",
        "requested_fields": []
    }

    # 1. Bill ID
    entities["bill_id"] = extract_bill_id(query)

    # 2. Bill name
    entities["bill_name"] = extract_bill_name(query)

    # 3. Category
    entities["category"] = extract_bill_category(query)

    # 4. Due date
    due_date, date_span = extract_bill_due_date(query)

    entities["due_date"] = due_date

    # Remove the date before extracting an amount.
    text_for_amount = query

    if date_span:
        text_for_amount = (
            query[:date_span[0]]
            + " "
            + query[date_span[1]:]
        )

    # 5. Amount
    entities["amount"] = extract_bill_amount(text_for_amount)

    # 6. Payment status
    entities["bill_status"] = extract_bill_statuses(query)

    # 7. Relative date filter
    entities["date_filter"] = extract_bill_date_filter(query)

    # 8. Requested fields
    requested_fields = []

    asks_due_date = bool(
        re.search(
            r"\b(?:due date|payment date)\b",
            query
        )
        or re.search(
            r"\bwhen\s+(?:is|will|does)\b.*\bdue\b",
            query
        )
    )

    asks_amount = bool(
        re.search(
            r"\b(?:how much|what is the amount|"
            r"what amount|amount due|payment amount|"
            r"how much do i owe)\b",
            query
        )
    )

    asks_status = bool(
        re.search(
            r"\b(?:status|payment status|paid|payed|"
            r"settled|overdue|pending|unpaid)\b",
            query
        )
        or re.search(r"\bdid i pay\b", query)
        or re.search(r"\bis .* due\b", query)
    )

    asks_category = bool(
        re.search(r"\bcategory\b", query)
    )

    asks_bill_id = bool(
        re.search(
            r"\b(?:bill id|bill number|bill no\.?|bill #)\b",
            query
        )
    )

    asks_details = bool(
        re.search(
            r"\b(?:show details|show detail|bill details|"
            r"all information|information about|"
            r"retrieve|display bill details)\b",
            query
        )
    )

    if asks_due_date and not due_date:
        requested_fields.append("due_date")

    if asks_amount:
        requested_fields.append("amount")

    if asks_status:
        requested_fields.append("status")

    if asks_category:
        requested_fields.append("category")

    if asks_bill_id:
        requested_fields.append("bill_id")

    if asks_details:
        requested_fields = [
            "bill_name",
            "category",
            "amount",
            "due_date",
            "status"
        ]

    # A specific bill ID without a requested field means full details.
    if (
        entities["bill_id"]
        and not requested_fields
    ):
        requested_fields = [
            "bill_name",
            "category",
            "amount",
            "due_date",
            "status"
        ]

    entities["requested_fields"] = list(
        dict.fromkeys(requested_fields)
    )

    # 9. Query type
    has_specific_bill = bool(
        entities["bill_id"] or entities["bill_name"]
    )

    asks_due_check = bool(
        re.search(
            r"\b(?:is|am)\b.*\bdue\b",
            query
        )
        or re.search(
            r"\btell me if\b.*\bdue\b",
            query
        )
    )

    # Specific bill status checks must compare the actual DB status.
    if asks_due_check and has_specific_bill:
        query_type = "due_check"

    elif (
        entities["bill_status"]
        and has_specific_bill
        and "status" in entities["requested_fields"]
    ):
        query_type = "specific_status"

    elif entities["bill_status"]:
        query_type = "status"

    elif asks_due_date and not due_date:
        query_type = "due_date"

    elif "amount" in entities["requested_fields"]:
        query_type = "amount"

    elif asks_details or has_specific_bill:
        query_type = "details"

    else:
        query_type = "list"

    entities["query_type"] = query_type

    return entities


# ---------------------------------------------------------------------------------------------------

# extract entity for check_transaction and transaction_fiter / monthly_comparison_transcation / total_expense_transcation


def match_alias(text, alias_dictionary):

    matches = []

    for canonical_name, aliases in alias_dictionary.items():

        for alias in aliases:

            pattern = (
                rf"(?<!\w){re.escape(alias.lower())}(?!\w)"
            )

            if re.search(pattern, text):

                matches.append(
                    (len(alias), canonical_name)
                )

    if not matches:
        return None

    # Prefer the longest matching alias
    matches.sort(key=lambda item: item[0], reverse=True)

    return matches[0][1]


# =========================================================
# 6. RELATIVE PERIOD EXTRACTION
# =========================================================

def extract_relative_period(text):

    patterns = [
        (r"\b(today|current day)\b", "today"),
        (r"\b(yesterday|previous day)\b", "yesterday"),

        (r"\b(this week|current week|week to date|wtd)\b", "this_week"),
        (r"\b(last week|previous week)\b", "last_week"),

        (r"\b(this month|current month|month to date|mtd)\b", "this_month"),
        (r"\b(last month|previous month|prior month)\b", "last_month"),

        (r"\b(this year|current year|year to date|ytd)\b", "this_year"),
        (r"\b(last year|previous year)\b", "last_year"),

        (r"\b(this quarter|current quarter)\b", "this_quarter"),
        (r"\b(last quarter|previous quarter)\b", "last_quarter"),

        (r"\b(last|past)\s+24\s+hours?\b", "last_24_hours"),
        (r"\b(last|past)\s+7\s+days?\b", "last_7_days"),
        (r"\b(last|past)\s+15\s+days?\b", "last_15_days"),
        (r"\b(last|past)\s+30\s+days?\b", "last_30_days"),
        (r"\b(last|past)\s+90\s+days?\b", "last_90_days"),

        (r"\b(past|last)\s+week\b", "last_7_days"),
        (r"\b(past|last)\s+month\b", "last_30_days"),

        (r"\b(last|past)\s+3\s+months?\b", "last_3_months"),
        (r"\b(last|past)\s+6\s+months?\b", "last_6_months"),
        (r"\b(last|past)\s+12\s+months?\b", "last_12_months")
    ]

    for pattern, period in patterns:

        if re.search(pattern, text):
            return period

    return None


# =========================================================
# 7. MONTH EXTRACTION
# =========================================================

def extract_months(text):

    months = []

    numeric_months = re.findall(
        r"(?<!\d)(20\d{2})[-/]?(0[1-9]|1[0-2])(?!\d)",
        text
    )

    for year, month in numeric_months:

        value = f"{year}-{month}"

        if value not in months:
            months.append(value)

    month_names = {
        "january": "01", "jan": "01",
        "february": "02", "feb": "02",
        "march": "03", "mar": "03",
        "april": "04", "apr": "04",
        "may": "05",
        "june": "06", "jun": "06",
        "july": "07", "jul": "07",
        "august": "08", "aug": "08",
        "september": "09", "sep": "09", "sept": "09",
        "october": "10", "oct": "10",
        "november": "11", "nov": "11",
        "december": "12", "dec": "12"
    }

    for month_name, month_number in month_names.items():

        patterns = [
            rf"\b{month_name}\s+(20\d{{2}})\b",
            rf"\b(20\d{{2}})\s+{month_name}\b"
        ]

        for pattern in patterns:

            for year in re.findall(pattern, text, re.IGNORECASE):

                value = f"{year}-{month_number}"

                if value not in months:
                    months.append(value)

    return sorted(months)


# =========================================================
# 8. DATE RANGE EXTRACTION
# =========================================================

def extract_date_range(text):

    patterns = [
        r"\b\d{4}-\d{2}-\d{2}\b",
        r"\b\d{4}/\d{2}/\d{2}\b",
        r"\b\d{8}\b",
        r"\b\d{2}-\d{2}-\d{4}\b",
        r"\b\d{2}/\d{2}/\d{4}\b",
        r"\b\d{2}\.\d{2}\.\d{4}\b"
    ]

    date_matches = []

    for pattern in patterns:
        date_matches.extend(re.findall(pattern, text))

    date_matches = list(dict.fromkeys(date_matches))

    formats = [
        "%Y-%m-%d",
        "%Y/%m/%d",
        "%Y%m%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%d.%m.%Y"
    ]

    parsed_dates = []

    for date_value in date_matches:

        for fmt in formats:

            try:
                parsed = datetime.strptime(
                    date_value, fmt
                ).date()

                parsed_dates.append(parsed)
                break

            except ValueError:
                continue

    if not parsed_dates:
        return {}

    if len(parsed_dates) == 1:

        return {
            "transaction_date": parsed_dates[0].isoformat()
        }

    return {
        "start_date": min(parsed_dates).isoformat(),
        "end_date": max(parsed_dates).isoformat()
    }


# =========================================================
# 9. TRANSACTION TYPE
# =========================================================

def extract_transaction_type(text):

    debit_patterns = [
        r"\bdebit\b",
        r"\bexpenses?\b",
        r"\bspending\b",
        r"\bspent\b",
        r"\boutflows?\b",
        r"\bwithdrawals?\b",
        r"\bpurchases?\b"
    ]

    credit_patterns = [
        r"\bcredit\b",
        r"\bincome\b",
        r"\binflows?\b",
        r"\bdeposits?\b",
        r"\breceived\b",
        r"\bsalary\b",
        r"\bearnings?\b"
    ]

    debit = any(re.search(p, text) for p in debit_patterns)
    credit = any(re.search(p, text) for p in credit_patterns)

    if debit and not credit:
        return "debit"

    if credit and not debit:
        return "credit"

    return None


# =========================================================
# 10. AMOUNT EXTRACTION
# =========================================================

def extract_transaction_amount(text):

    patterns = [
        r"(?:₹|rs\.?|inr)\s*([\d,]+(?:\.\d{1,2})?)",

        r"\b(?:above|greater than|more than|over|exceeding)"
        r"\s+(?:₹|rs\.?|inr)?\s*([\d,]+(?:\.\d{1,2})?)",

        r"\b(?:below|less than|under)"
        r"\s+(?:₹|rs\.?|inr)?\s*([\d,]+(?:\.\d{1,2})?)",

        r"\b(?:equal to|exactly)"
        r"\s+(?:₹|rs\.?|inr)?\s*([\d,]+(?:\.\d{1,2})?)"
    ]

    for pattern in patterns:

        match = re.search(pattern, text, re.IGNORECASE)

        if match:

            try:
                return Decimal(
                    match.group(1).replace(",", "")
                )

            except InvalidOperation:
                continue

    return None


def extract_amount_operator(text):

    if re.search(
        r"\b(above|greater than|more than|over|exceeding)\b",
        text
    ):
        return ">"

    if re.search(
        r"\b(below|less than|under)\b",
        text
    ):
        return "<"

    if re.search(
        r"\b(equal to|exactly)\b",
        text
    ):
        return "="

    return None


# =========================================================
# 11. TRANSACTION LIMIT
# =========================================================

def extract_transaction_limit(text):

    patterns = [
        r"\blast\s+(\d+)\s+transactions?\b",
        r"\btop\s+(\d+)\s+transactions?\b",
        r"\bfirst\s+(\d+)\s+transactions?\b",
        r"\bshow\s+(\d+)\s+transactions?\b"
    ]

    for pattern in patterns:

        match = re.search(pattern, text)

        if match:
            return int(match.group(1))

    return None


# =========================================================
# 12. MAIN TRANSACTION ENTITY EXTRACTION
# =========================================================

def extract_transaction_entities(message, intent=None):

    text = str(message).lower().strip()

    entities = {
        "intent": intent,

        "transaction_type": None,
        "category": [],
        "merchant": None,
        "payment_method": None,

        "bank_name": None,
        "account_type": None,
        "account_id": None,

        "amount": None,
        "amount_operator": None,
        "limit": None,

        "year_month": None,
        "year": None,

        "relative_period": None,
        "period_type": None,

        "transaction_date": None,
        "start_date": None,
        "end_date": None,

        "comparison_month": None,
        "comparison_months": [],
        "comparison_period": None,

        "metric": "transaction_amount",
        "aggregation": None
    }

    # -----------------------------------------------------
    # 1. Intent inference
    # -----------------------------------------------------

    if not intent:

        if re.search(
            r"\b(compare|comparison|comparing|trend|versus|vs)\b",
            text
        ):

            intent = "monthly_comparison_transcation"

        elif re.search(
            r"\b(total|sum|overall)\b.*"
            r"\b(expense|spending|debit)\b",
            text
        ):

            intent = "total_expense_transcation"

        else:

            intent = "check_transaction_transaction_filters"

    entities["intent"] = intent

    # -----------------------------------------------------
    # 2. Common extraction
    # -----------------------------------------------------

    entities["transaction_type"] = extract_transaction_type(text)
    entities["amount"] = extract_transaction_amount(text)
    entities["amount_operator"] = extract_amount_operator(text)
    entities["limit"] = extract_transaction_limit(text)

    # -----------------------------------------------------
    # 3. Date extraction
    # -----------------------------------------------------

    relative_period = extract_relative_period(text)
    date_entities = extract_date_range(text)
    months = extract_months(text)

    if relative_period:

        entities["relative_period"] = relative_period
        entities["period_type"] = "relative"

    elif date_entities:

        entities.update(date_entities)
        entities["period_type"] = "custom"

    if months:
        entities["year_month"] = months[0]

    if not date_entities:

        year_match = re.search(r"\b(20\d{2})\b", text)

        if year_match:
            entities["year"] = int(year_match.group(1))

    # -----------------------------------------------------
    # 4. Monthly comparison
    # -----------------------------------------------------

    if intent == "monthly_comparison_transcation":

        entities["aggregation"] = "compare"

        if len(months) >= 2:

            entities["comparison_months"] = months[:2]
            entities["comparison_month"] = months[0]
            entities["comparison_period"] = "two_explicit_months"

        elif relative_period == "this_month":

            entities["comparison_period"] = "current_vs_previous_month"

        elif relative_period == "last_month":

            entities["comparison_period"] = "previous_vs_month_before"

        elif re.search(r"\b(last|past)\s+two\s+months\b", text):

            entities["comparison_period"] = "last_two_months"

        elif re.search(r"\b(last|past)\s+three\s+months\b", text):

            entities["comparison_period"] = "last_three_months"

        elif re.search(r"\b(previous|prior)\s+month\b", text):

            entities["comparison_period"] = "previous_month"

        elif len(months) == 1:

            entities["comparison_period"] = "previous_month"

        else:

            entities["comparison_period"] = "current_vs_previous_month"

        if re.search(
            r"\b(count|number|volume|how many|records)\b",
            text
        ):

            entities["metric"] = "transaction_count"

        return entities

    # -----------------------------------------------------
    # 5. Total expense
    # -----------------------------------------------------

    if intent == "total_expense_transcation":

        entities["aggregation"] = "sum"

        entities["transaction_type"] = "debit"

        if re.search(
            r"\b(credit|income|inflow|deposit)\b",
            text
        ):

            entities["transaction_type"] = "credit"

        if relative_period:

            entities["period_type"] = "relative"

        elif date_entities:

            entities["period_type"] = "custom"

        elif months:

            entities["period_type"] = "month"

        elif entities["year"]:

            entities["period_type"] = "year"

        else:

            entities["period_type"] = "all_time"

        return entities

    # -----------------------------------------------------
    # 6. Transaction filters
    # -----------------------------------------------------

    if intent == "check_transaction_transaction_filters":

        # CATEGORY
        entities["category"] = []

        matched_category = match_alias(
            text,
            CATEGORY_ALIASES
        )

        if matched_category:
            entities["category"] = [matched_category.title()]

        # PAYMENT METHOD
        matched_payment = match_alias(
            text,
            PAYMENT_METHOD_ALIASES
        )

        if matched_payment:
            entities["payment_method"] = matched_payment.title()

        # BANK
        matched_bank = match_alias(
            text,
            BANK_ALIASES
        )

        if matched_bank:
            entities["bank_name"] = matched_bank.title()

        # MERCHANT: longest phrase first
        for merchant in sorted(
            set(MERCHANTS),
            key=len,
            reverse=True
        ):

            pattern = (
                rf"(?<!\w){re.escape(merchant.lower())}(?!\w)"
            )

            if re.search(pattern, text):

                entities["merchant"] = merchant.title()
                break

        # ACCOUNT TYPE
        if re.search(r"\bsavings?\s+account\b", text):

            entities["account_type"] = "Savings"

        elif re.search(r"\bcurrent\s+account\b", text):

            entities["account_type"] = "Current"

        elif re.search(r"\bsalary\s+account\b", text):

            entities["account_type"] = "Salary"

        # ACCOUNT ID
        account_match = re.search(
            r"\baccount\s*(?:id|number|no\.?)?\s*[:#-]?\s*(\d+)\b",
            text
        )

        if account_match:

            entities["account_id"] = int(
                account_match.group(1)
            )

        # PERIOD TYPE
        if not entities["period_type"]:

            if months:
                entities["period_type"] = "month"

            elif entities["year"]:
                entities["period_type"] = "year"

            else:
                entities["period_type"] = "all_time"

        return entities

    return entities


# ---------------------------------------------------------------------------------------------------

# extract entity for financial_goals

import re

def _matches(text, patterns):
    return any(re.search(pattern, text) for pattern in patterns)


def extract_financial_goal_entities(user_query):

    if not isinstance(user_query, str) or not user_query.strip():
        raise ValueError("user_query must be a non-empty string.")

    message = re.sub(
        r"\s+", " ", user_query.lower()
    ).strip()

    entities = {
        "goal_name": None,
        "goal_action": None,
        "goal_scope": "single",
        "sort_by": None,
        "sort_order": "ASC",
        "requested_fields": []
    }

    # --------------------------------------------------
    # 1. Extract goal name (longest match first)
    # --------------------------------------------------

    aliases = []

    for canonical_name, goal_aliases in GOAL_ALIASES.items():

        for alias in goal_aliases:
            aliases.append((alias, canonical_name))

    aliases.sort(
        key=lambda item: len(item[0]),
        reverse=True
    )

    for alias, canonical_name in aliases:

        pattern = (
            r"(?<!\w)" +
            re.escape(alias) +
            r"(?!\w)"
        )

        if re.search(pattern, message):

            entities["goal_name"] = canonical_name
            break

    # --------------------------------------------------
    # 2. Detect sorting requests
    # --------------------------------------------------

    sort_patterns = [
        (
            "target_amount",
            [
                r"\border(?:ed)? by target amount\b",
                r"\bsort .*goals by target amount\b"
            ],
            "ASC"
        ),

        (
            "target_date",
            [
                r"\border(?:ed)? by target dates?\b",
                r"\bsort .*goals by .*target dates?\b",
                r"\bsort .*goals by .*target date\b"
            ],
            "ASC"
        ),

        (
            "remaining_amount",
            [
                r"\bgoals that i need to save more money for\b",
                r"\bgoals with the most remaining\b",
                r"\bgoals ordered by remaining amount\b"
            ],
            "DESC"
        )
    ]

    for sort_field, patterns, order in sort_patterns:

        if _matches(message, patterns):

            entities.update({
                "goal_action": "summary",
                "goal_scope": "all",
                "sort_by": sort_field,
                "sort_order": order
            })

            return entities

    # --------------------------------------------------
    # 3. Count financial goals
    # --------------------------------------------------

    if _matches(message, [
        r"\bhow many (?:financial |savings )?goals\b",
        r"\bcount (?:my )?(?:financial |savings )?goals\b",
        r"\bnumber of (?:my )?(?:financial |savings )?goals\b"
    ]):

        entities["goal_action"] = "goal_count"
        entities["goal_scope"] = "all"

        return entities

    # --------------------------------------------------
    # 4. Aggregate calculations across all goals
    # --------------------------------------------------

    aggregate_patterns = [

        (
            "total_target_amount",
            [
                r"\btotal target amount\b",
                r"\bcombined target\b",
                r"\btotal target\b",
                r"\bhow much money am i trying to save overall\b",
                r"\bhow much do i need in total to reach\b"
            ]
        ),

        (
            "total_saved_amount",
            [
                r"\bhow much have i saved across all\b",
                r"\btotal current savings\b",
                r"\btotal amount saved\b",
                r"\bhow much money have i put aside for all\b"
            ]
        ),

        (
            "total_remaining_amount",
            [
                r"\btotal amount remaining\b",
                r"\bhow much more do i need to save for all\b",
                r"\bremaining across my financial goals\b",
                r"\bhow much more do i need to save for all my goals\b"
            ]
        )
    ]

    for action, patterns in aggregate_patterns:

        if _matches(message, patterns):

            entities["goal_action"] = action
            entities["goal_scope"] = "all"

            return entities

    if _matches(message, [
            r"\bis my .+ goal on track\b",
            r"\bis .* on track based on my current savings\b"
        ]):
            entities["goal_action"] = "on_track"

    # --------------------------------------------------
    # 5. Overall progress
    # --------------------------------------------------

    if _matches(message, [
        r"\boverall progress\b",
        r"\bwhat percentage of all my financial goals\b",
        r"\bpercentage of all my goals\b",
        r"\boverall.*goals.*funded\b"
    ]):

        entities["goal_action"] = "progress"
        entities["goal_scope"] = "all"

        return entities

    # --------------------------------------------------
    # 6. Ranking and comparison
    # --------------------------------------------------

    ranking_patterns = [

        (
            "highest_target",
            [
                r"\bhighest target amount\b",
                r"\bgoal with the highest target\b",
                r"\bhighest target\b"
            ]
        ),

        (
            "lowest_target",
            [
                r"\blowest target amount\b",
                r"\bgoal with the lowest target\b",
                r"\blowest target\b"
            ]
        ),

        (
            "most_saved",
            [
                r"\bsaved the most\b",
                r"\bmost savings\b",
                r"\bsaved the most toward\b"
            ]
        ),

        (
            "least_saved",
            [
                r"\bsaved the least\b",
                r"\bleast savings\b",
                r"\bsaved the least toward\b"
            ]
        ),

        (
            "nearest_deadline",
            [
                r"\bnearest deadline\b",
                r"\bnext upcoming deadline\b",
                r"\bclosest deadline\b",
                r"\bnext deadline\b",
                r"\bupcoming deadline\b"
            ]
        ),

        (
            "latest_deadline",
            [
                r"\blatest target date\b",
                r"\blatest deadline\b",
                r"\blatest date\b"
            ]
        ),

        (
            "closest_to_completion",
            [
                r"\bclosest to completing\b",
                r"\bclosest to completion\b",
                r"\bgoal .*closest to completing\b"
            ]
        ),

        (
            "furthest_from_target",
            [
                r"\bfurthest from (?:its |the )?target\b",
                r"\bfurthest from its goal\b"
            ]
        )
    ]

    for action, patterns in ranking_patterns:

        if _matches(message, patterns):

            entities["goal_action"] = action
            entities["goal_scope"] = "all"

            return entities

    # --------------------------------------------------
    # 7. All-goal listing and summary
    # --------------------------------------------------

    list_patterns = [
        r"\bshow .*all .*goals\b",
        r"\bshow .*every .*goal\b",
        r"\bdisplay .*all .*goals\b",
        r"\blist .*goals\b",
        r"\bwhat financial goals have i created\b",
        r"\bwhat goals have i created\b",
        r"\bwhich goals am i saving for\b",
        r"\bwhich financial goals are\b",
        r"\boverview of all my financial goals\b",
        r"\bsummary of (?:my )?(?:financial |savings )?goals\b",
        r"\bcan i see my financial goal summary\b",
        r"\ball my goals and their progress\b",
        r"\bshow every goal in my savings plan\b",
        r"\bshow the target amount and deadline for each\b",
        r"\bdisplay all my goal targets and current savings\b",
        r"\blist my goals with their saved amounts\b",
        r"\blist my financial goals with target dates\b",
        r"\bshow my goal targets and how much is left\b",
        r"\bshow all goals linked to my profile\b",
        r"\bshow my target and saved amount\b",
        r"\bcompare my current savings with the target\b",
        r"\bshow all my goal details\b",
        r"\bgive me an overview of my goals\b",
        r"\bgive me a summary of all my goals\b",
        r"\bshow the progress of each of my goals\b",
        r"\bshow all my goals and their progress\b",
        r"\bwhat are my current savings targets\b",
        r"\bshow goals that i need to save more money for\b",
        r"\bshow my financial goals\b",
        r"\bshow my savings goals\b",
        r"\bshow my goal targets and saved amounts\b",
        r"\bshow my financial goals with target dates\b",
        r"\bshow my goals with their progress\b",
    ]

    if _matches(message, list_patterns):

        entities["goal_action"] = (
            "details" if entities["goal_name"]
            else "summary"
        )

        entities["goal_scope"] = (
            "single" if entities["goal_name"]
            else "all"
        )

        return entities

    # --------------------------------------------------
    # 8. Single-goal actions
    # --------------------------------------------------

    if _matches(message, [
        r"\bhow much more do i need to save\b",
        r"\bhow much is still left to save\b",
        r"\bwhat amount remains\b",
        r"\bwhat is the gap between my savings and\b",
        r"\bhow far am i from reaching\b",
        r"\bhow much more money should i set aside\b",
        r"\bhow much is still left\b",
        r"\bremaining amount\b"
    ]):

        entities["goal_action"] = "remaining_amount"

    elif _matches(message, [
        r"\bwhat percentage of my .+ goal have i saved\b",
        r"\bwhat percent of my .+ target is complete\b",
        r"\bwhat is the progress\b",
        r"\bhow much progress have i made\b",
        r"\bgive me the progress\b",
        r"\bhow close am i to\b",
        r"\bis my .+ goal on track\b",
        r"\bwhat is the progress on\b"
    ]):

        entities["goal_action"] = "progress"

    elif _matches(message, [
        r"\bhow much have i saved\b",
        r"\bhow much have i put toward\b",
        r"\bhow much have i contributed\b",
        r"\bcurrent saved amount\b",
        r"\bamount saved\b",
        r"\bsavings so far\b",
        r"\bcurrent savings\b"
    ]):

        entities["goal_action"] = "saved_amount"

    elif _matches(message, [
        r"\btarget amount\b",
        r"\bsavings target\b",
        r"\bhow much am i planning to save\b",
        r"\bwhat amount am i aiming for\b",
        r"\bwhat amount am i trying to save\b",
        r"\bhow much should i save\b",
        r"\bwhat is my savings target\b",
        r"\bwhat amount am i aiming\b"
    ]):

        entities["goal_action"] = "target_amount"

    elif _matches(message, [
        r"\btarget date\b",
        r"\bdeadline\b",
        r"\bby what date\b",
        r"\bwhen do i plan to reach\b",
        r"\bexpected completion date\b",
        r"\bwhen is the target date\b"
    ]):

        entities["goal_action"] = "target_date"

    elif _matches(message, [
        r"\bshow me my financial goal\b",
        r"\bshow me the details\b",
        r"\bdisplay my .+ goal information\b",
        r"\btell me about my\b",
        r"\bdetails of my\b",
        r"\bgoal information\b",
        r"\bshow my .+ goal\b"
    ]):

        entities["goal_action"] = "details"

    else:

        entities["goal_action"] = "details"

    entities["goal_scope"] = "single"

    return entities
  

# ---------------------------------------------------------------------------------------------------

# extract entity for recent_transactions

def _find_alias(text, aliases):

    matches = []

    for canonical, values in aliases.items():

        for value in values:

            pattern = (
                r"(?<!\w)" +
                re.escape(value) +
                r"(?!\w)"
            )

            for match in re.finditer(pattern, text):

                matches.append((
                    len(value),
                    match.start(),
                    canonical
                ))

    if not matches:
        return None

    # Prefer the longest alias.
    matches.sort(
        key=lambda item: (-item[0], item[1])
    )

    return matches[0][2]


def extract_recent_transaction_entities(user_query):

    if not isinstance(user_query, str) or not user_query.strip():
        raise ValueError(
            "user_query must be a non-empty string."
        )

    message = re.sub(
        r"\s+", " ", user_query.lower()
    ).strip()

    entities = {
        "limit": 10,
        "bank_name": None,
        "account_type": None,
        "account_name": None,
        "category": None,
        "transaction_type": None,
        "period": None,
        "sort_by": "transaction_date_desc"
    }

    # --------------------------------------------------
    # 1. Extract transaction limit
    # --------------------------------------------------

    limit_patterns = [
        r"\blast\s+(\d+)\b",
        r"\b(?:show|list|display|get|find)\s+(?:me\s+)?(?:the\s+)?(\d+)\b",
        r"\b(\d+)\s+(?:most\s+)?(?:recent|latest)\b",
        r"\b(\d+)\s+transactions?\b"
    ]

    for pattern in limit_patterns:

        match = re.search(pattern, message)

        if match:
            entities["limit"] = int(match.group(1))
            break

    entities["limit"] = max(
        1, min(entities["limit"], 100)
    )

    # --------------------------------------------------
    # 2. Extract bank name
    # --------------------------------------------------

    entities["bank_name"] = _find_alias(
        message,
        BANK_ALIASES
    )

    # --------------------------------------------------
    # 3. Extract account type
    # --------------------------------------------------

    entities["account_type"] = _find_alias(
        message,
        ACCOUNT_TYPE_ALIASES
    )

    # --------------------------------------------------
    # 4. Extract numbered account
    # --------------------------------------------------

    numbered_account = re.search(
        r"\b(saving|savings|current|salary)\s+account\s+(\d+)\b",
        message
    )

    if numbered_account:

        account_type = numbered_account.group(1)

        entities["account_type"] = (
            "Savings"
            if account_type in ("saving", "savings")
            else account_type.title()
        )

        entities["account_name"] = (
            f"{entities['account_type']} Account "
            f"{numbered_account.group(2)}"
        )

    elif entities["bank_name"] and entities["account_type"]:

        entities["account_name"] = (
            f"{entities['bank_name']} "
            f"{entities['account_type']} Account"
        )

    # --------------------------------------------------
    # 5. Extract category
    # --------------------------------------------------

    category = _find_alias(
        message,
        CATEGORY_ALIASES
    )

    # Salary Account must not be confused with
    # Salary transaction category.
    if (
        category == "Salary"
        and entities["account_type"] == "Salary"
    ):
        category = None

    entities["category"] = category

    # --------------------------------------------------
    # 6. Extract debit / credit
    # --------------------------------------------------

    debit_found = bool(re.search(
        r"\b(debit|debits|payments|expenses|spending)\b",
        message
    ))
    
    credit_found = bool(re.search(
        r"\b(credit|credits|deposits|income)\b",
        message
    ))
    
    if debit_found and not credit_found:
        entities["transaction_type"] = "debit"
    
    elif credit_found and not debit_found:
        entities["transaction_type"] = "credit"
    
    else:
        entities["transaction_type"] = None
    
    # --------------------------------------------------
    # 7. Extract relative date period
    # --------------------------------------------------

    if re.search(
        r"\b(last|past)\s+few\s+days\b",
        message
    ):

        entities["period"] = {
            "type": "last_n_days",
            "days": 7
        }

    else:

        match = re.search(
            r"\b(?:last|past)\s+(\d+)\s+days?\b",
            message
        )

        if match:

            entities["period"] = {
                "type": "last_n_days",
                "days": int(match.group(1))
            }

        elif re.search(r"\btoday\b", message):

            entities["period"] = "today"

        elif re.search(r"\byesterday\b", message):

            entities["period"] = "yesterday"

        elif re.search(
            r"\bthis week\b|\bcurrent week\b",
            message
        ):

            entities["period"] = "this_week"

        elif re.search(
            r"\bthis month\b|\bcurrent month\b",
            message
        ):

            entities["period"] = "this_month"

    return entities

# ---------------------------------------------------------------------------------------------------

# extract entity for total_income

def extract_total_income_entities(message):

    text = message.lower().strip()

    entities = {
        "year_month": None,
        "income_type": "credit_deposit",
        "aggregation": "sum",
        "period_type": "all_time",
        "start_date": None,
        "end_date": None
    }

    today = date.today()
    now = datetime.now()

    # =====================================================
    # 2. MONTH PATTERNS
    # =====================================================

    month_patterns = [

        # YYYY-MM or YYYY/MM
        (
            r"(?<!\d)(20\d{2})[-/](0[1-9]|1[0-2])(?!\d)",
            "ym"
        ),

        # YYYYMM
        (
            r"(?<!\d)(20\d{2})(0[1-9]|1[0-2])(?!\d)",
            "ym"
        ),

        # MM-YYYY or MM/YYYY
        (
            r"(?<!\d)(0[1-9]|1[0-2])[-/](20\d{2})(?!\d)",
            "my"
        ),

        # June 2026 or Jun 2026
        (
            r"\b(january|february|march|april|may|june|july|"
            r"august|september|sept|sep|october|november|december|"
            r"jan|feb|mar|apr|jun|jul|aug|oct|nov|dec)"
            r"\s+(20\d{2})\b",
            "name_year"
        ),

        # 2026 June or 2026 Jun
        (
            r"\b(20\d{2})\s+"
            r"(january|february|march|april|may|june|july|"
            r"august|september|sept|sep|october|november|december|"
            r"jan|feb|mar|apr|jun|jul|aug|oct|nov|dec)\b",
            "year_name"
        )
    ]

    # =====================================================
    # 3. EXTRACT MONTH AND YEAR
    # =====================================================

    for pattern, pattern_type in month_patterns:

        match = re.search(pattern, text, re.IGNORECASE)

        if not match:
            continue

        if pattern_type == "ym":

            year = int(match.group(1))
            month = int(match.group(2))

        elif pattern_type == "my":

            month = int(match.group(1))
            year = int(match.group(2))

        elif pattern_type == "name_year":

            month = MONTHS[match.group(1).lower()]
            year = int(match.group(2))

        else:

            year = int(match.group(1))
            month = MONTHS[match.group(2).lower()]

        entities["year_month"] = f"{year:04d}-{month:02d}"
        entities["period_type"] = "month"
        break

    # =====================================================
    # 4. EXPLICIT DATE RANGE
    # Example: from 20260801 to 20260831
    # =====================================================

    date_range_patterns = [
        (
            r"\b(20\d{2})(\d{2})(\d{2})\s+"
            r"(?:to|until|till|through)\s+"
            r"(20\d{2})(\d{2})(\d{2})\b",
            "compact"
        ),
        (
            r"\b(20\d{2})-(\d{2})-(\d{2})\s+"
            r"(?:to|until|till|through)\s+"
            r"(20\d{2})-(\d{2})-(\d{2})\b",
            "separated"
        )
    ]

    date_range_found = False

    for pattern, pattern_type in date_range_patterns:

        match = re.search(pattern, text)

        if not match:
            continue

        y1, m1, d1, y2, m2, d2 = map(
            int, match.groups()
        )

        start = date(y1, m1, d1)
        end = date(y2, m2, d2)

        if end < start:
            raise ValueError("End date cannot be before start date.")

        entities["year_month"] = None
        entities["period_type"] = "custom_range"
        entities["start_date"] = start
        entities["end_date"] = end + timedelta(days=1)

        date_range_found = True
        break

    # =====================================================
    # 5. EXPLICIT SINGLE DATE
    # =====================================================

    if not date_range_found:

        single_date_match = re.search(
            r"\b(20\d{2})-(\d{2})-(\d{2})\b",
            text
        )

        if single_date_match:

            year, month, day = map(
                int, single_date_match.groups()
            )

            selected_date = date(year, month, day)

            entities["year_month"] = None
            entities["period_type"] = "specific_date"
            entities["start_date"] = selected_date
            entities["end_date"] = selected_date + timedelta(days=1)

    # =====================================================
    # 6. RELATIVE DATE PERIODS
    # =====================================================

    if not date_range_found and entities["period_type"] not in (
        "specific_date", "month"
    ):

        # Today
        if re.search(r"\btoday\b", text):

            start = datetime.combine(today, datetime.min.time())

            entities["period_type"] = "today"
            entities["start_date"] = start
            entities["end_date"] = start + timedelta(days=1)

        # Yesterday
        elif re.search(r"\byesterday\b", text):

            selected_date = today - timedelta(days=1)
            start = datetime.combine(
                selected_date, datetime.min.time()
            )

            entities["period_type"] = "yesterday"
            entities["start_date"] = start
            entities["end_date"] = start + timedelta(days=1)

        # Past 24 hours
        elif re.search(r"\b(?:past|last)\s+24\s+hours?\b", text):

            entities["period_type"] = "rolling_hours"
            entities["start_date"] = now - timedelta(hours=24)
            entities["end_date"] = now

        # Last N days
        elif re.search(
            r"\b(?:last|past)\s+(\d+)\s+days?\b", text
        ):

            match = re.search(
                r"\b(?:last|past)\s+(\d+)\s+days?\b", text
            )

            days = int(match.group(1))

            entities["period_type"] = "rolling_days"
            entities["start_date"] = now - timedelta(days=days)
            entities["end_date"] = now

        # Month to date
        elif re.search(
            r"\bmonth\s+to\s+date\b|\bmonth-to-date\b", text
        ):

            entities["period_type"] = "month_to_date"
            entities["start_date"] = date(today.year, today.month, 1)
            entities["end_date"] = now

        # Week to date
        elif re.search(
            r"\bweek\s+to\s+date\b|\bweek-to-date\b", text
        ):

            entities["period_type"] = "week_to_date"

            start_day = today - timedelta(days=today.weekday())

            entities["start_date"] = start_day
            entities["end_date"] = now

        # Year to date
        elif re.search(
            r"\byear\s+to\s+date\b|\byear-to-date\b", text
        ):

            entities["period_type"] = "year_to_date"
            entities["start_date"] = date(today.year, 1, 1)
            entities["end_date"] = now

        # This week
        elif re.search(r"\bthis\s+week\b", text):

            start = today - timedelta(days=today.weekday())

            entities["period_type"] = "this_week"
            entities["start_date"] = start
            entities["end_date"] = start + timedelta(days=7)

        # Last week
        elif re.search(r"\blast\s+week\b", text):

            this_week = today - timedelta(days=today.weekday())

            entities["period_type"] = "last_week"
            entities["start_date"] = this_week - timedelta(days=7)
            entities["end_date"] = this_week

        # This month
        elif re.search(r"\b(?:this|current)\s+month\b", text):

            start = date(today.year, today.month, 1)

            if today.month == 12:
                end = date(today.year + 1, 1, 1)
            else:
                end = date(today.year, today.month + 1, 1)

            entities["year_month"] = "this_month"
            entities["period_type"] = "month"
            entities["start_date"] = start
            entities["end_date"] = end

        # Last month
        elif re.search(r"\b(?:last|previous)\s+month\b", text):

            if today.month == 1:
                year, month = today.year - 1, 12
            else:
                year, month = today.year, today.month - 1

            start = date(year, month, 1)

            if month == 12:
                end = date(year + 1, 1, 1)
            else:
                end = date(year, month + 1, 1)

            entities["year_month"] = "last_month"
            entities["period_type"] = "month"
            entities["start_date"] = start
            entities["end_date"] = end

        # This year
        elif re.search(r"\bthis\s+year\b", text):

            entities["period_type"] = "this_year"
            entities["start_date"] = date(today.year, 1, 1)
            entities["end_date"] = date(today.year + 1, 1, 1)

        # Last year
        elif re.search(r"\blast\s+year\b", text):

            entities["period_type"] = "last_year"
            entities["start_date"] = date(today.year - 1, 1, 1)
            entities["end_date"] = date(today.year, 1, 1)

        # This quarter / current quarter
        elif re.search(
            r"\b(?:this|current)\s+quarter\b", text
        ):

            quarter = ((today.month - 1) // 3) + 1
            start_month = (quarter - 1) * 3 + 1

            start = date(today.year, start_month, 1)

            if quarter == 4:
                end = date(today.year + 1, 1, 1)
            else:
                end = date(today.year, start_month + 3, 1)

            entities["period_type"] = "this_quarter"
            entities["start_date"] = start
            entities["end_date"] = end

        # Last quarter
        elif re.search(r"\blast\s+quarter\b", text):

            quarter = ((today.month - 1) // 3) + 1

            if quarter == 1:
                year = today.year - 1
                quarter = 4
            else:
                year = today.year
                quarter -= 1

            start_month = (quarter - 1) * 3 + 1

            start = date(year, start_month, 1)

            if quarter == 4:
                end = date(year + 1, 1, 1)
            else:
                end = date(year, start_month + 3, 1)

            entities["period_type"] = "last_quarter"
            entities["start_date"] = start
            entities["end_date"] = end

        # Past week = rolling 7 days
        elif re.search(r"\bpast\s+week\b", text):

            entities["period_type"] = "rolling_days"
            entities["start_date"] = now - timedelta(days=7)
            entities["end_date"] = now

        # Past month = rolling 30 days
        elif re.search(r"\bpast\s+month\b", text):

            entities["period_type"] = "rolling_days"
            entities["start_date"] = now - timedelta(days=30)
            entities["end_date"] = now

    # =====================================================
    # 7. INCOME TYPE
    # =====================================================

    if re.search(r"\b(inflow|inflows)\b", text):

        entities["income_type"] = "inflow"

    elif re.search(
        r"\b(credit|credits|deposit|deposits|income|earn|earned|"
        r"receive|received|incoming|salary)\b",
        text
    ):

        entities["income_type"] = "credit_deposit"

    return entities

# ---------------------------------------------------------------------------------------------------

# extract entity for total_saving

def extract_savings_entities(message):

    text = message.lower().strip()

    entities = {
        "savings_metric": "total_saved",
        "savings_scope": "all_goals",
        "goal_name": None
    }

    # A. Detect all-goals requests
    all_goals_patterns = [
        r"\ball\s+(?:of\s+)?(?:my\s+)?(?:financial\s+)?goals?\b",
        r"\bacross\s+all\s+(?:my\s+)?(?:financial\s+)?goals?\b",
        r"\bevery\s+(?:financial\s+)?goal\b",
        r"\ball\s+my\s+financial\s+goal\b",
        r"\ball\s+goals\b",
        r"\bcombined\s+(?:amount\s+)?saved\b",
        r"\bcumulative\s+saving\b",
        r"\btotal\s+saving(?:s)?\b",
        r"\bcurrent\s+total\s+saved\b",
        r"\bsaved\s+in\s+total\b"
    ]

    is_all_goals = any(
        re.search(pattern, text)
        for pattern in all_goals_patterns
    )

    if is_all_goals:
        return entities

    # B. Extract a specific goal name
    goal_patterns = [
        # saved for my vacation goal
        r"\bfor\s+(?:my\s+)?(.+?)\s+goal\b",

        # goal named vacation
        r"\bgoal\s+(?:named|called)\s+(.+?)(?:[?.!,]|$)",

        # savings for vacation
        r"\bsavings?\s+for\s+(?:my\s+)?(.+?)(?:[?.!,]|$)",

        # saved toward vacation
        r"\bsaved\s+toward\s+(?:my\s+)?(.+?)(?:[?.!,]|$)"
    ]

    generic_names = {
        "all", "all my", "all financial",
        "all my financial", "every",
        "every financial", "my", "financial",
        "all goals", "goals"
    }

    for pattern in goal_patterns:

        match = re.search(pattern, text)

        if not match:
            continue

        goal_name = match.group(1).strip(" ?.!,")
        goal_name = re.sub(r"\s+", " ", goal_name)

        if goal_name and goal_name not in generic_names:

            entities["goal_name"] = goal_name
            entities["savings_scope"] = "specific_goal"

            return entities

    # C. Default: all goals
    return entities

# ---------------------------------------------------------------------------------------------------

# extract entity for user_information

import re


def extract_user_profile_entities(message):

    text = message.lower().strip()

    entities = {
        "info_type": "all",
        "requested_fields": []
    }

    field_patterns = {
        "account_holder": [
            r"\baccount holder\b",
            r"\bholder detail(?:s)?\b",
            r"\bholder information\b",
            r"\bfull name\b",
            r"\bmy name\b"
        ],
        "username": [
            r"\buser\s*name\b",
            r"\busername\b",
            r"\bwhat username\b"
        ],
        "email": [
            r"\bemail\b",
            r"\be-mail\b"
        ],
        "city": [
            r"\bcity\b",
            r"\blocation in my profile\b"
        ],
        "created_at": [
            r"\bcreate date\b",
            r"\bcreated date\b",
            r"\bcreation date\b",
            r"\bregistration date\b",
            r"\bregister(?:ed|ation)?\b",
            r"\bwhen did i join\b",
            r"\baccount creation\b"
        ]
    }

    # General requests for the complete profile
    all_profile_patterns = [
        r"\bpersonal information\b",
        r"\bpersonal details\b",
        r"\bprofile details\b",
        r"\baccount information\b",
        r"\baccount details\b",
        r"\bmy profile\b",
        r"\bprofile information\b"
    ]

    if any(
        re.search(pattern, text)
        for pattern in all_profile_patterns
    ):
        entities["info_type"] = "all"
        return entities

    # Identify requested fields
    requested_fields = []

    for field, patterns in field_patterns.items():

        if any(re.search(pattern, text) for pattern in patterns):
            requested_fields.append(field)

    # Avoid duplicate fields
    requested_fields = list(dict.fromkeys(requested_fields))

    if requested_fields:
        entities["requested_fields"] = requested_fields

        if len(requested_fields) == 1:
            entities["info_type"] = requested_fields[0]
        else:
            entities["info_type"] = "multiple"

    else:
        entities["info_type"] = "all"

    return entities

