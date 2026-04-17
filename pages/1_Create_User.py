import streamlit as st
import mysql.connector
import bcrypt
from database import get_connection

# check if user is authenticated as admin
if not st.session_state.get("authenticated", False):
    st.error("❌ You Must Be Logged In As Admin To Access This Page")
    st.stop()

# set page title
st.title("Create User 👤")

# create a form to register new users
with st.form("create_user_form"):
    name = st.text_input("Name", placeholder="Enter Your Name")
    username = st.text_input("Username", placeholder="Enter Your Username")
    email = st.text_input("Email", placeholder="Enter Your Email")
    password = st.text_input("Password", type="password", placeholder="Enter Password")
    password_confirm = st.text_input("Confirm Password", type="password", placeholder="Confirm Password")
    age = st.number_input("Age", min_value=0, step=1)
    phone = st.text_input("Phone", placeholder="Enter Your Phone Number")
    isAdmin = st.checkbox("Is Admin?", value=False)
    submit_button = st.form_submit_button("Create User", use_container_width=True)

# process form submission
if submit_button:
    # validate user input
    if not name or not username or not email or not password or not password_confirm or not phone:
        st.error("❌ Please Fill In All Fields")
    elif "@" not in email:
        st.error("❌ Please Enter A Valid Email Address")
    elif password != password_confirm:
        st.error("❌ Passwords Do Not Match")
    elif len(password) < 8:
        st.error("❌ Password Must Be At Least 8 Characters")
    else:
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            # encrypt the password using bcrypt for security
            salt = bcrypt.gensalt()
            password_hashed = bcrypt.hashpw(password.encode(), salt)
            
            # insert new user into database
            query = "INSERT INTO users (name, username, email, password, age, phone, isAdmin) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            cursor.execute(query, (name, username, email, password_hashed, age, phone, isAdmin))
            
            conn.commit()
            cursor.close()
            conn.close()
            
            st.success("✅ User Created Successfully")
            st.balloons()
        except mysql.connector.Error as err:
            if err.errno == 1062:  # error duplicate email or username
                st.error("❌ The Email Or Username Is Already Registered")
            else:
                st.error(f"❌ Error: {err}")
