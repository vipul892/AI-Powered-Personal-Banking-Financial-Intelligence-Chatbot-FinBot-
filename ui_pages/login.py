
import streamlit as st
from textwrap import dedent

from authentication.auth import login_user
from authentication.session import create_session


def render_html(content):

    st.markdown(
        dedent(content).strip(),
        unsafe_allow_html=True
    )


def show_login():

    render_html("""
    <div class="auth-heading">
        Welcome Back!
    </div>

    <div class="auth-subheading">
        Enter your credentials to access your account.
    </div>
    """)

    with st.form("finbot_login_form"):

        email = st.text_input(
            "Email Address",
            placeholder="name@example.com"
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password"
        )

        submitted = st.form_submit_button(
            "Sign In →",
            use_container_width=True
        )

    if submitted:

        email = email.strip().lower()

        if not email or not password:

            st.warning("Please enter your email and password.")

        else:

            result = login_user(
                email=email,
                password=password
            )

            if result["success"]:

                create_session(result["user"])

                st.success("Login successful!")

                st.rerun()

            else:

                st.error(result["message"])

    render_html("""
    <div class="auth-security">
        🔒 Your account information is protected.
    </div>
    """)