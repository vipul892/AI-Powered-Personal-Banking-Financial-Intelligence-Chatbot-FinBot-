
from pathlib import Path
from datetime import date, datetime
import re

import pandas as pd
from mysql.connector import Error
from streamlit import table

from database.connection import get_db_connection
from authentication.password import hash_password


# =====================================================
# PROJECT PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "clean"


# =====================================================
# DATE COLUMNS
# Adjust these if your MySQL schema uses different types.
# =====================================================

DATETIME_COLUMNS = {"created_at"}

DATE_COLUMNS = {
    "transaction_date",
    "due_date",
    "target_date",
}


# =====================================================
# CSV TO MYSQL TABLE CONFIGURATION
# Dependencies are used to prevent child imports after
# a parent table import fails.
# =====================================================

TABLE_CONFIG = [
    {
    "file": "users_cleaned.csv",
    "table": "users",
    "columns": [
        "user_id",
        "first_name",
        "last_name",
        "email",
        "username",
        "password_hash",
        "city",
        "created_at"
    ],
    "required": ["user_id"],
    "primary_key": "user_id",
    "depends_on": [],
    "foreign_keys": [],
    },
    {
        "file": "accounts_cleaned.csv",
        "table": "accounts",
        "columns": [
            "account_id", "user_id", "account_name",
            "account_type", "current_balance"
        ],
        "required": ["account_id", "user_id"],
        "primary_key": "account_id",
        "depends_on": ["users"],
        "foreign_keys": [
            {
                "column": "user_id",
                "parent_table": "users",
                "parent_column": "user_id",
                "nullable": False,
            }
        ],
    },
    {
        "file": "transaction_cleaned.csv",
        "table": "transactions",
        "columns": [
            "transaction_id", "user_id", "account_id",
            "transaction_date", "transaction_type",
            "category", "merchant", "description",
            "amount", "payment_method"
        ],
        "required": ["transaction_id", "user_id"],
        "primary_key": "transaction_id",
        "depends_on": ["users", "accounts"],
        "foreign_keys": [
            {
                "column": "user_id",
                "parent_table": "users",
                "parent_column": "user_id",
                "nullable": False,
            },
            {
                "column": "account_id",
                "parent_table": "accounts",
                "parent_column": "account_id",
                "nullable": True,
            },
        ],
    },
    {
        "file": "budgets_cleaned.csv",
        "table": "budgets",
        "columns": [
            "budget_id", "user_id", "category",
            "budget_month", "budget_amount",
            "actual_spending"
        ],
        "required": ["budget_id", "user_id"],
        "primary_key": "budget_id",
        "depends_on": ["users"],
        "foreign_keys": [
            {
                "column": "user_id",
                "parent_table": "users",
                "parent_column": "user_id",
                "nullable": False,
            }
        ],
    },
    {
        "file": "bills_cleaned.csv",
        "table": "bills",
        "columns": [
            "bill_id", "user_id", "bill_name",
            "category", "amount", "due_date",
            "recurring", "status"
        ],
        "required": ["bill_id", "user_id"],
        "primary_key": "bill_id",
        "depends_on": ["users"],
        "foreign_keys": [
            {
                "column": "user_id",
                "parent_table": "users",
                "parent_column": "user_id",
                "nullable": False,
            }
        ],
    },
    {
        "file": "financial_goals_cleaned.csv",
        "table": "financial_goals",
        "columns": [
            "goal_id", "user_id", "goal_name",
            "target_amount", "current_amount",
            "target_date", "status"
        ],
        "required": ["goal_id", "user_id"],
        "primary_key": "goal_id",
        "depends_on": ["users"],
        "foreign_keys": [
            {
                "column": "user_id",
                "parent_table": "users",
                "parent_column": "user_id",
                "nullable": False,
            }
        ],
    },
]


# =====================================================
# VALUE NORMALIZATION
# =====================================================

def is_missing(value):
    if value is None:
        return True

    try:
        return bool(pd.isna(value))
    except (TypeError, ValueError):
        return False


# def normalize_date(value, column_name):
#     """Convert supported date strings to MySQL date/datetime values."""

#     if is_missing(value):
#         return None

#     value = str(value).strip()

#     if value.lower() in {"", "nan", "nat", "none", "null"}:
#         return None

#     # Excel/CSV may represent date values as YYYYMMDD.
#     if re.fullmatch(r"\d{8}", value):
#         formats = ["%Y%m%d"]
#     # Support YYYYMM for monthly budget values.
#     elif column_name == "budget_month" and re.fullmatch(
#         r"\d{6}", value
#     ):
#         formats = ["%Y%m"]
#     else:
#         formats = [
#             "%d-%m-%Y",
#             "%d-%m-%Y %H:%M:%S",
#             "%d/%m/%Y",
#             "%d/%m/%Y %H:%M:%S",
#             "%d-%B-%Y",
#             "%d-%b-%Y",
#             "%d/%B/%Y",
#             "%d/%b/%Y",
#             "%Y-%m-%d",
#             "%Y-%m-%d %H:%M:%S",
#             "%Y/%m/%d",
#             "%Y/%m/%d %H:%M:%S",
#             "%Y-%m",
#         ]

#     parsed = None

#     for fmt in formats:
#         try:
#             parsed = datetime.strptime(value, fmt)
#             break
#         except ValueError:
#             continue

#     if parsed is None:
#         raise ValueError(
#             f"Invalid date '{value}' in column '{column_name}'. "
#             "Check the CSV date format."
#         )

#     if column_name in DATETIME_COLUMNS:
#         return parsed

#     return parsed.date()

def normalize_date(value, column_name):
    """Normalize date columns and store budget_month as YYYY-MM."""

    if is_missing(value):
        return None

    value = str(value).strip()

    if value.lower() in {"", "nan", "nat", "none", "null"}:
        return None

    # Budget month: always return YYYY-MM as a string.
    if column_name == "budget_month":

        formats = [
            "%Y-%m",       # 2026-10
            "%Y-%m-%d",    # 2026-10-01
            "%Y/%m/%d",    # 2026/10/01
            "%Y%m",        # 202610
            "%Y%m%d",      # 20261001
            "%d-%m-%Y",    # 01-10-2026
            "%d/%m/%Y",    # 01/10/2026
        ]

        for fmt in formats:
            try:
                parsed = datetime.strptime(value, fmt)
                return parsed.strftime("%Y-%m")
            except ValueError:
                continue

        raise ValueError(
            f"Invalid budget month '{value}'. "
            "Expected formats such as YYYY-MM or YYYY-MM-DD."
        )

    # Other date/datetime columns
    if re.fullmatch(r"\d{8}", value):
        formats = ["%Y%m%d"]
    else:
        formats = [
            "%d-%m-%Y",
            "%d-%m-%Y %H:%M:%S",
            "%d/%m/%Y",
            "%d/%m/%Y %H:%M:%S",
            "%d-%B-%Y",
            "%d-%b-%Y",
            "%d/%B/%Y",
            "%d/%b/%Y",
            "%Y-%m-%d",
            "%Y-%m-%d %H:%M:%S",
            "%Y/%m/%d",
            "%Y/%m/%d %H:%M:%S",
        ]

    parsed = None

    for fmt in formats:
        try:
            parsed = datetime.strptime(value, fmt)
            break
        except ValueError:
            continue

    if parsed is None:
        raise ValueError(
            f"Invalid date '{value}' in column '{column_name}'. "
            "Check the CSV date format."
        )

    if column_name in DATETIME_COLUMNS:
        return parsed

    return parsed.date()


def normalize_id(value, column_name):
    """Normalize integer IDs while preserving nullable foreign keys."""

    if is_missing(value) or str(value).strip() == "":
        return None

    numeric_value = pd.to_numeric(value, errors="coerce")

    if pd.isna(numeric_value) or float(numeric_value) % 1 != 0:
        raise ValueError(
            f"Invalid integer ID '{value}' in column '{column_name}'."
        )

    return int(numeric_value)


def convert_value(value):
    if is_missing(value):
        return None

    if isinstance(value, pd.Timestamp):
        return value.to_pydatetime()

    if hasattr(value, "item"):
        value = value.item()

    return value


# =====================================================
# FOREIGN KEY VALIDATION
# =====================================================

def get_parent_ids(connection, parent_table, parent_column):
    # Table and column names come only from the static configuration.
    sql = (
        f"SELECT `{parent_column}` "
        f"FROM `{parent_table}`"
    )

    cursor = connection.cursor()

    try:
        cursor.execute(sql)
        return {int(row[0]) for row in cursor.fetchall()}
    finally:
        cursor.close()


def validate_foreign_keys(connection, df, config):
    """Remove rows that reference nonexistent parent records."""

    for fk in config["foreign_keys"]:
        column = fk["column"]

        if column not in df.columns:
            continue

        parent_ids = get_parent_ids(
            connection,
            fk["parent_table"],
            fk["parent_column"],
        )

        # Nullable foreign keys can remain NULL.
        valid_mask = df[column].apply(
            lambda value: (
                value is None
                or is_missing(value)
                or str(value).strip() == ""
            ) if fk["nullable"] else False
        )

        valid_mask = valid_mask | df[column].apply(
            lambda value: (
                False
                if is_missing(value) or str(value).strip() == ""
                else int(value) in parent_ids
            )
        )

        invalid_count = int((~valid_mask).sum())

        if invalid_count:
            print(
                f"WARNING: Skipping {invalid_count} rows in "
                f"{config['table']} because {column} references "
                f"missing records in {fk['parent_table']}."
            )

        df = df.loc[valid_mask].copy()

    return df


# =====================================================
# LOAD ONE CSV FILE
# =====================================================

def load_csv_to_mysql(connection, config):
    file_path = DATA_DIR / config["file"]
    table = config["table"]

    print(f"\nProcessing: {config['file']}")

    if not file_path.is_file():
        print(f"ERROR: File not found: {file_path}")
        return False

    try:
        df = pd.read_csv(file_path)
        df.columns = df.columns.str.strip()

        missing_required = [
            col for col in config["required"]
            if col not in df.columns
        ]

        if missing_required:
            print("ERROR: Required columns missing:", missing_required)
            print("Available columns:", df.columns.tolist())
            return False

        # =====================================================
        # PASSWORD HASHING FOR USERS TABLE
        # =====================================================

        if table == "users":
            
            if "password_hash" not in df.columns:
                print("ERROR: Password hash column missing from users CSV.")
                return False

            # Reject missing passwords instead of importing users
            # without valid credentials.
            missing_passwords = (
                df["password_hash"].isna()
                | df["password_hash"].astype(str).str.strip().eq("")
            )

            if missing_passwords.any():
                print(
                    f"ERROR: {missing_passwords.sum()} users have "
                    f"missing password hashes. Fix the CSV before importing."
                )
                return False

            # Generate bcrypt hashes
            df["password_hash"] = df["password_hash"].apply(
                lambda password: hash_password(str(password))
                )

            # # Remove normal passwords from the DataFrame
            # df.drop(columns=["password"], inplace=True)

            # Select columns for MySQL insertion
            insert_columns = [
                col for col in config["columns"]
                if col in df.columns
                ]

            # Add password_hash to the insertion columns
            if "password_hash" not in insert_columns:
                insert_columns.append("password_hash")

        else:
            # Select columns for MySQL insertion
            insert_columns = [
                col for col in config["columns"]
                if col in df.columns
                ]


        if not insert_columns:
            print("ERROR: No matching columns found.")
            return False

        # Remove rows missing required identifiers.
        valid_mask = df[config["required"]].notna().all(axis=1)
        invalid_count = int((~valid_mask).sum())

        if invalid_count:
            print(
                f"WARNING: Skipping {invalid_count} rows "
                "with missing required identifiers."
            )

        df = df.loc[valid_mask, insert_columns].copy()

        # Normalize all ID columns present in this table.
        id_columns = {
            config["primary_key"],
            *config["required"],
            *[
                fk["column"]
                for fk in config["foreign_keys"]
            ],
        }

        for col in id_columns:
            if col in df.columns:
                df[col] = df[col].apply(
                    lambda value: normalize_id(value, col)
                )

        # Stop if a required ID is invalid or missing.
        for col in config["required"]:
            if df[col].isna().any():
                print(
                    f"ERROR: Required identifier '{col}' "
                    "contains invalid or missing values."
                )
                return False

        # Reject duplicate primary keys inside the CSV.
        primary_key = config["primary_key"]

        if df[primary_key].duplicated().any():
            print(
                f"ERROR: Duplicate {primary_key} values found "
                "in the CSV. Clean them before importing."
            )
            return False

        # Normalize date columns before SQL insertion.
        for col in DATETIME_COLUMNS | DATE_COLUMNS | {"budget_month"}:
            if col in df.columns:
                df[col] = df[col].apply(
                    lambda value: normalize_date(value, col)
                )

        # Remove rows whose foreign keys do not exist.
        df = validate_foreign_keys(connection, df, config)

        if df.empty:
            print("WARNING: No valid records to import.")
            return False

        # Convert NaN/NaT to None for SQL NULL.
        df = df.astype(object)
        df = df.where(pd.notna(df), None)

        records = [
            tuple(convert_value(value) for value in row)
            for row in df.itertuples(index=False, name=None)
        ]

        columns_sql = ", ".join(
            f"`{col}`" for col in insert_columns
        )
        placeholders = ", ".join(["%s"] * len(insert_columns))

        sql = (
            f"INSERT INTO `{table}` "
            f"({columns_sql}) VALUES ({placeholders})"
        )

        cursor = connection.cursor()

        try:
            batch_size = 1000
            total_inserted = 0

            for start in range(0, len(records), batch_size):
                batch = records[start:start + batch_size]
                cursor.executemany(sql, batch)
                total_inserted += cursor.rowcount

            connection.commit()

            print(
                f"SUCCESS: {table}: "
                f"{total_inserted} rows inserted."
            )
            return True

        except Error:
            connection.rollback()
            raise

        finally:
            cursor.close()

    except (Error, ValueError, OSError, TypeError) as error:
        connection.rollback()
        print(f"FAILED: {table}: {error}")
        return False


# =====================================================
# MAIN FUNCTION
# =====================================================

def main():
    print("=" * 60)
    print("PERSONAL BANKING CSV IMPORT")
    print("=" * 60)

    print("Project directory:", BASE_DIR)
    print("CSV directory:", DATA_DIR)

    if not DATA_DIR.is_dir():
        print("ERROR: Clean data directory does not exist.")
        return

    connection = get_db_connection()

    if connection is None:
        print("ERROR: MySQL connection failed.")
        return

    results = {}

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE()")
        database_name = cursor.fetchone()[0]
        cursor.close()

        print("Connected database:", database_name)

        for config in TABLE_CONFIG:
            table = config["table"]
            dependencies = config["depends_on"]

            failed_dependencies = [
                dependency
                for dependency in dependencies
                if results.get(dependency) is not True
            ]

            if failed_dependencies:
                print(
                    f"\nSKIPPED: {config['file']} because "
                    f"these dependencies did not import "
                    f"successfully: {failed_dependencies}"
                )
                results[table] = False
                continue

            results[table] = load_csv_to_mysql(
                connection,
                config
            )

    finally:
        connection.close()

    print("\n" + "=" * 60)
    print("IMPORT SUMMARY")
    print("=" * 60)

    failed_tables = [
        table for table, success in results.items()
        if not success
    ]

    if failed_tables:
        print("Failed or skipped tables:")
        for table in failed_tables:
            print(" -", table)
        print("Fix the reported errors before retrying.")
    else:
        print("All six CSV files imported successfully.")

    print("=" * 60)


if __name__ == "__main__":
    main()
