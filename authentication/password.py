import bcrypt

# HASH PASSWORD


def hash_password(password: str) -> str:

    if not password:
        raise ValueError("Password cannot be empty.")

    password_bytes = password.encode("utf-8")

    salt = bcrypt.gensalt(rounds=12)

    hashed_password = bcrypt.hashpw(
        password_bytes,
        salt
    )

    return hashed_password.decode("utf-8")


# =====================================================
# VERIFY PASSWORD
# =====================================================

def verify_password(
    password: str,
    hashed_password: str
) -> bool:

    if not password or not hashed_password:
        return False

    try:

        return bcrypt.checkpw(
            password.encode("utf-8"),
            hashed_password.encode("utf-8")
        )

    except (ValueError, TypeError):
        return False
