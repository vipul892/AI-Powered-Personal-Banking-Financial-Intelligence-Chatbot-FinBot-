
import streamlit as st


# =====================================================
# 1. INITIALIZE SESSION
# =====================================================

def initialize_session():

    defaults = {
        "authenticated": False,
        "user_id": None,
        "first_name": None,
        "last_name": None,
        "email": None,
        "city": None,
        "created_at": None,
        "messages": [],
        "page": "Login",
        "pending_query": None
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


# =====================================================
# 2. CREATE USER SESSION
# =====================================================

def create_session(user):

    if not isinstance(user, dict):
        raise ValueError("Invalid user information.")

    required_fields = [
        "user_id",
        "first_name",
        "last_name",
        "email",
        "city"
    ]

    missing_fields = [
        field for field in required_fields
        if user.get(field) is None
    ]

    if missing_fields:
        raise ValueError(
            f"Missing user information: {missing_fields}"
        )

    # Make sure session variables exist
    initialize_session()

    st.session_state.authenticated = True

    st.session_state.user_id = user["user_id"]
    st.session_state.first_name = user["first_name"]
    st.session_state.last_name = user["last_name"]
    st.session_state.email = user["email"]
    st.session_state.city = user["city"]
    st.session_state.created_at = user.get("created_at")

    st.session_state.messages = []
    st.session_state.pending_query = None
    st.session_state.page = "Chatbot"


# =====================================================
# 3. CHECK AUTHENTICATION
# =====================================================

def is_authenticated():

    initialize_session()

    return (
        st.session_state.get("authenticated", False)
        and st.session_state.get("user_id") is not None
    )


# =====================================================
# 4. GET AUTHENTICATED USER ID
# =====================================================

def get_authenticated_user_id():

    if not is_authenticated():
        return None

    return st.session_state.user_id


# =====================================================
# 5. GET AUTHENTICATED USER DETAILS
# =====================================================

def get_authenticated_user():

    if not is_authenticated():
        return None

    return {
        "user_id": st.session_state.user_id,
        "first_name": st.session_state.first_name,
        "last_name": st.session_state.last_name,
        "email": st.session_state.email,
        "city": st.session_state.city,
        "created_at": st.session_state.created_at
    }


# =====================================================
# 6. LOGOUT
# =====================================================

def logout_user():

    initialize_session()

    st.session_state.authenticated = False

    st.session_state.user_id = None
    st.session_state.first_name = None
    st.session_state.last_name = None
    st.session_state.email = None
    st.session_state.city = None
    st.session_state.created_at = None

    st.session_state.messages = []
    st.session_state.pending_query = None
    st.session_state.page = "Login"
