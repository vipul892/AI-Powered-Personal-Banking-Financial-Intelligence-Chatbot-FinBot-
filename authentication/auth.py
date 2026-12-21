
import re
import mysql.connector

from database.connection import get_db_connection

from authentication.password import (
    hash_password,
    verify_password
)


# =========================================================
# 1. EMAIL VALIDATION
# =========================================================

def validate_email(email):

    if not isinstance(email, str):
        return False

    email = email.strip().lower()

    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

    return bool(re.match(pattern, email))


# =========================================================
# 2. PASSWORD VALIDATION
# =========================================================

def validate_password(password):

    if not isinstance(password, str):
        return False, "Invalid password."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    if not re.search(r"[A-Z]", password):
        return False, "Password must contain an uppercase letter."

    if not re.search(r"[a-z]", password):
        return False, "Password must contain a lowercase letter."

    if not re.search(r"\d", password):
        return False, "Password must contain a number."

    if not re.search(r"[^A-Za-z0-9]", password):
        return False, "Password must contain a special character."

    return True, "Valid password."


# =========================================================
# 3. USER REGISTRATION
# =========================================================

def register_user(
    first_name,
    last_name,
    email,
    password,
    city
):

    connection = None
    cursor = None

    try:

        # -------------------------------------------------
        # INPUT VALIDATION
        # -------------------------------------------------

        first_name = (
            first_name.strip()
            if isinstance(first_name, str) else ""
        )

        last_name = (
            last_name.strip()
            if isinstance(last_name, str) else ""
        )

        email = (
            email.strip().lower()
            if isinstance(email, str) else ""
        )

        city = (
            city.strip()
            if isinstance(city, str) else ""
        )

        if not first_name or not last_name:

            return {
                "success": False,
                "message": "First name and last name are required."
            }

        if not city:

            return {
                "success": False,
                "message": "City is required."
            }

        if not validate_email(email):

            return {
                "success": False,
                "message": "Please enter a valid email address."
            }

        # -------------------------------------------------
        # PASSWORD VALIDATION
        # -------------------------------------------------

        is_valid, message = validate_password(password)

        if not is_valid:

            return {
                "success": False,
                "message": message
            }

        # -------------------------------------------------
        # PASSWORD HASHING
        # -------------------------------------------------

        password_hash = hash_password(password)

        # -------------------------------------------------
        # DATABASE CONNECTION
        # -------------------------------------------------

        connection = get_db_connection()

        if connection is None or not connection.is_connected():

            return {
                "success": False,
                "message": "Unable to connect to the database."
            }

        cursor = connection.cursor()

        # -------------------------------------------------
        # CHECK EXISTING EMAIL
        # -------------------------------------------------

        check_sql = """
            SELECT user_id
            FROM users
            WHERE email = %s
            LIMIT 1
        """

        cursor.execute(check_sql, (email,))

        existing_user = cursor.fetchone()

        if existing_user:

            return {
                "success": False,
                "message": "An account with this email already exists."
            }

        # -------------------------------------------------
        # INSERT NEW USER
        # user_id is generated automatically by MySQL.
        # -------------------------------------------------

        insert_sql = """
            INSERT INTO users (
                first_name,
                last_name,
                email,
                password_hash,
                city,
                created_at
            )
            VALUES (%s, %s, %s, %s, %s, CURRENT_TIMESTAMP)
        """

        cursor.execute(
            insert_sql,
            (
                first_name,
                last_name,
                email,
                password_hash,
                city
            )
        )

        connection.commit()

        user_id = cursor.lastrowid

        return {
            "success": True,
            "message": "Registration successful.",
            "user_id": user_id
        }

    except mysql.connector.IntegrityError as error:

        if connection and connection.is_connected():
            connection.rollback()

        print("Registration integrity error:", error)

        return {
            "success": False,
            "message": "This email or another unique field is already registered."
        }

    except Exception as error:

        if connection and connection.is_connected():
            connection.rollback()

        print(
            f"Registration error: {type(error).__name__}: {error}"
        )

        return {
            "success": False,
            "message": "Unable to register. Please try again."
        }

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# =========================================================
# 4. USER LOGIN
# =========================================================
def login_user(email, password):

    connection = None
    cursor = None

    try:

        # INPUT VALIDATION

        email = (
            email.strip().lower()
            if isinstance(email, str) else ""
        )

        if not email or not isinstance(password, str) or not password:

            return {
                "success": False,
                "message": "Email and password are required."
            }

        if not validate_email(email):

            return {
                "success": False,
                "message": "Please enter a valid email address."
            }

        # DATABASE CONNECTION

        connection = get_db_connection()

        if connection is None or not connection.is_connected():

            return {
                "success": False,
                "message": "Unable to connect to the database."
            }

        cursor = connection.cursor(dictionary=True)

        # FETCH USER

        login_sql = """
            SELECT
                user_id,
                first_name,
                last_name,
                email,
                password_hash,
                city,
                created_at
            FROM users
            WHERE email = %s
            LIMIT 1
        """

        cursor.execute(login_sql, (email,))

        user = cursor.fetchone()

        # VERIFY USER

        if not user:

            return {
                "success": False,
                "message": "Invalid email or password."
            }

        stored_hash = user.get("password_hash")

        if not stored_hash:

            return {
                "success": False,
                "message": "Invalid email or password."
            }

        # VERIFY PASSWORD

        if not verify_password(password, stored_hash):

            return {
                "success": False,
                "message": "Invalid email or password."
            }

        # LOGIN SUCCESS

        return {
            "success": True,
            "message": "Login successful.",

            "user": {
                "user_id": user["user_id"],
                "first_name": user["first_name"],
                "last_name": user["last_name"],
                "email": user["email"],
                "city": user["city"],
                "created_at": user["created_at"]
            }
        }

    except Exception as error:

        print(
            f"Login error: {type(error).__name__}: {error}"
        )

        return {
            "success": False,
            "message": "Unable to login. Please try again."
        }

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()