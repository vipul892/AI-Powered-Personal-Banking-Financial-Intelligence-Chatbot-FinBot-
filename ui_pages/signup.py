
# import re
# import streamlit as st

# from authentication.auth import register_user

# # =====================================================
# # EMAIL VALIDATION
# # =====================================================

# def validate_email(email):

#     pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

#     return bool(
#         re.match(pattern, email)
#     )


# # =====================================================
# # SIGNUP PAGE
# # =====================================================

# def show_signup():

#     st.write("")

#     st.html("""
#     <div style="margin-bottom:20px;">

#         <div style="
#             font-size:25px;
#             font-weight:750;
#             color:#102A43;
#         ">
#             Create Account
#         </div>

#         <div style="
#             font-size:13px;
#             color:#718096;
#             margin-top:5px;
#         ">
#             Join FinBot and manage your finances smarter.
#         </div>

#     </div>
#     """)

#     # REGISTRATION FORM

#     with st.form("finbot_signup_form"):

#         # NAME

#         col1, col2 = st.columns(2)

#         with col1:

#             first_name = st.text_input(
#                 "First Name",
#                 placeholder="First name"
#             )

#         with col2:

#             last_name = st.text_input(
#                 "Last Name",
#                 placeholder="Last name"
#             )

#         # EMAIL

#         email = st.text_input(
#             "Email Address",
#             placeholder="name@example.com"
#         )

#         # CITY

#         city = st.text_input(
#             "City",
#             placeholder="Enter your city"
#         )

#         # PASSWORD

#         col3, col4 = st.columns(2)

#         with col3:

#             password = st.text_input(
#                 "Password",
#                 type="password",
#                 placeholder="Create password"
#             )

#         with col4:

#             confirm_password = st.text_input(
#                 "Confirm Password",
#                 type="password",
#                 placeholder="Confirm password"
#             )

#         st.write("")

#         submitted = st.form_submit_button(
#             "Create Account  →",
#             use_container_width=True
#         )

#         if submitted:

#             # CLEAN INPUTS

#             first_name = first_name.strip()
#             last_name = last_name.strip()
#             email = email.strip().lower()
#             city = city.strip()

#             # VALIDATION

#             if not all([
#                 first_name,
#                 last_name,
#                 email,
#                 city,
#                 password,
#                 confirm_password
#             ]):

#                 st.warning(
#                     "Please fill in all fields."
#                 )

#             elif not validate_email(email):

#                 st.error(
#                     "Please enter a valid email address."
#                 )

#             elif len(password) < 8:

#                 st.error(
#                     "Password must contain at least 8 characters."
#                 )

#             elif password != confirm_password:

#                 st.error(
#                     "Password and confirm password do not match."
#                 )

#             else:

#                 try:

#                     result = register_user(
#                         first_name=first_name,
#                         last_name=last_name,
#                         email=email,
#                         password=password,
#                         city=city
#                     )

#                     if result["success"]:

#                         st.success(
#                             "Account created successfully!"
#                         )

#                         st.info(
#                             "Your account is ready. "
#                             "Please open the Login tab to sign in."
#                         )

#                     else:

#                         st.error(result["message"])

#                 except Exception as e:

#                     st.error(
#                         "Registration failed. Please try again."
#                     )

#                     print(f"Registration error: {e}")

#     st.write("")

#     st.html("""
#     <div style="
#         background:#EAF7F1;
#         border-radius:9px;
#         padding:12px;
#         text-align:center;
#         font-size:12px;
#         color:#157347;
#     ">
#         🛡️ Secure registration with password protection.
#     </div>
#     """)


import re
import streamlit as st
from textwrap import dedent

from authentication.auth import register_user


def render_html(content):

    st.markdown(
        dedent(content).strip(),
        unsafe_allow_html=True
    )


def validate_email(email):

    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

    return bool(
        re.fullmatch(pattern, email.strip())
    )


def show_signup():

    render_html("""
    <div class="auth-heading">
        Create Account
    </div>

    <div class="auth-subheading">
        Join FinBot and manage your finances smarter.
    </div>
    """)

    with st.form("finbot_signup_form"):

        col1, col2 = st.columns(2)

        with col1:

            first_name = st.text_input(
                "First Name",
                placeholder="First name"
            )

        with col2:

            last_name = st.text_input(
                "Last Name",
                placeholder="Last name"
            )

        email = st.text_input(
            "Email Address",
            placeholder="name@example.com"
        )

        city = st.text_input(
            "City",
            placeholder="Enter your city"
        )

        col3, col4 = st.columns(2)

        with col3:

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Create password"
            )

        with col4:

            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Confirm password"
            )

        submitted = st.form_submit_button(
            "Create Account →",
            use_container_width=True
        )

    if submitted:

        first_name = first_name.strip()
        last_name = last_name.strip()
        email = email.strip().lower()
        city = city.strip()

        if not all([
            first_name,
            last_name,
            email,
            city,
            password,
            confirm_password
        ]):

            st.warning("Please fill in all fields.")

        elif not validate_email(email):

            st.error("Please enter a valid email address.")

        elif len(password) < 8:

            st.error(
                "Password must contain at least 8 characters."
            )

        elif password != confirm_password:

            st.error(
                "Password and confirm password do not match."
            )

        else:

            result = register_user(
                first_name=first_name,
                last_name=last_name,
                email=email,
                password=password,
                city=city
            )

            if result["success"]:

                st.success(
                    "Account created successfully!"
                )

                st.info(
                    "Your account is ready. "
                    "Please open the Login tab to sign in."
                )

            else:

                st.error(result["message"])

    render_html("""
    <div class="auth-security">
        🛡️ Secure registration with password protection.
    </div>
    """)

