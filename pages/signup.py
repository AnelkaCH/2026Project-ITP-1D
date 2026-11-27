import streamlit as st

from services.new_account_service import register_account
from services.validation_service import is_valid_email, is_valid_password


def show_signup():
    # Sign up page
    st.title("Create an Account")

    with st.form("signup_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")

        submitted = st.form_submit_button("Sign Up")

    if submitted:
        valid_email = is_valid_email(email)
        valid_password, password_message = is_valid_password(password)

        # Check all fields are filled
        if not email or not password or not confirm_password:
            st.error("Please fill in all required fields.")

        elif not valid_email:
            st.error("Invalid email format. Please enter a valid email address.")

        elif password != confirm_password:
            st.error("Passwords do not match.")

        elif not valid_password:
            st.error(password_message)

        else:
            # Save the new account
            success, message = register_account(email, password)

            if success:
                st.success(message)
            else:
                st.error(message)

    st.divider()

    # Go to login page
    if st.button("Already have an account? Log in"):
        st.switch_page(st.session_state.pages["login"])
