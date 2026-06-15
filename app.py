import streamlit as st
from db_c import conn_obj, cursor_obj

if "user" not in st.session_state:
    st.session_state.user = None

st.title("Media Platform")


def login_function():
    st.header("Login")

    with st.form("Login_Form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        btn = st.form_submit_button("Login")

        if btn:
            query = "SELECT * FROM users3 WHERE email=%s AND password=%s"
            values = (email, password)

            cursor_obj.execute(query, values)
            loggedin_user = cursor_obj.fetchone()

            if loggedin_user:
                st.session_state.user = loggedin_user
                st.success("Logged in successfully")
                st.rerun()
            else:
                st.error("Invalid Email or Password")


def signup_function():
    st.header("Sign Up")

    with st.form("SignUp_Form"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        btn = st.form_submit_button("Sign Up")

        if btn:
            try:
                query = "INSERT INTO users3(name,email,password) VALUES(%s,%s,%s)"
                values = (name, email, password)

                cursor_obj.execute(query, values)
                conn_obj.commit()

                st.success("User added successfully")
            except:
                st.error("Email already exists")


def dashboard():
    st.header("Dashboard")
    st.write(f"Welcome {st.session_state.user['name']}")

    if st.button("Logout"):
        st.session_state.user = None
        st.rerun()


if st.session_state.user is None:
    login, signup = st.tabs(["Login", "Sign Up"])

    with login:
        login_function()

    with signup:
        signup_function()
else:
    dashboard()