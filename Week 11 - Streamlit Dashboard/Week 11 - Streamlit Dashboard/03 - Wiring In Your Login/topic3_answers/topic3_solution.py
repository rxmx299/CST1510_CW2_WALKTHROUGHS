import bcrypt
import streamlit as st

from session import require_login

if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


def register(username, password):
    if username in st.session_state.users:
        return False
    st.session_state.users[username] = bcrypt.hashpw(
        password.encode(), bcrypt.gensalt()
    )
    return True


def login(username, password):
    hashed = st.session_state.users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)


# Questions 1 and 2: Register and log in using forms.
# Challenge: Show both forms while the user is logged out.
if not st.session_state.logged_in:
    with st.form("register_form"):
        new_username = st.text_input("Choose a username")
        new_password = st.text_input("Choose a password", type="password")
        submitted = st.form_submit_button("Register")

    if submitted:
        if register(new_username, new_password):
            st.success(f"Registered {new_username}.")
        else:
            st.error("That username is already taken.")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_submitted = st.form_submit_button("Log in")

    if login_submitted:
        if login(username, password):
            st.session_state.logged_in = True

            # Question 3: Rerun immediately to show the logged-in view.
            st.rerun()
        else:
            st.error("Incorrect login.")

# Question 4 and 6: Call the guard before the protected content.
require_login()

st.title("Protected Dashboard")
st.write("You are logged in.")