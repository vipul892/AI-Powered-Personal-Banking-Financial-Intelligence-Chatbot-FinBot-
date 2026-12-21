AI Personal Banking Chatbot - MESSY SYNTHETIC DATASET
========================================================
Purpose: EDA, cleaning, validation, feature engineering and NLP practice.

This data is completely synthetic. Do NOT load the messy files directly into
the final MySQL database. Clean and validate them first.

Intent groups include financial, user and account intents:
user_profile, user_name, user_email, user_city,
account_list, account_balance, account_details, account_type,
account_count, account_balance_by_type, account_transactions.

Deliberate quality issues:
- missing values
- duplicate rows
- duplicate transactions
- leading/trailing spaces
- inconsistent capitalization
- inconsistent categories/payment methods/account types
- currency symbols and commas in numeric fields
- negative transaction amounts
- malformed/mixed dates
- N/A/unknown values
- some missing user_id/account_id foreign keys
- duplicate/messy NLP text
- missing NLP text/intent values

Recommended workflow:
RAW -> EDA -> CLEANING -> VALIDATION -> FEATURE ENGINEERING -> CLEAN CSV
-> MySQL -> NLP/CHATBOT/ML
