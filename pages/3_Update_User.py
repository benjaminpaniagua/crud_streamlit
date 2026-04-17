import streamlit as st
import mysql.connector
import bcrypt
from database import get_connection

# check if user is authenticated as admin
if not st.session_state.get("authenticated", False):
    st.error("❌ You Must Be Logged In As Admin To Access This Page")
    st.stop()

# configure page layout
st.set_page_config(page_title="Update User", layout="wide")
st.title("✏️ Update User")

# function to get all users for dropdown selector
def get_all_users():
    """retrieve all users from database for selection"""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = "SELECT id, name, username, email FROM users ORDER BY name ASC"
        cursor.execute(query)
        users = cursor.fetchall()
        
        cursor.close()
        conn.close()
        return users
    except mysql.connector.Error as err:
        st.error(f"❌ Error: {err}")
        return []

# function to get specific user by id
def get_user_by_id(user_id):
    """get user information from database using user id"""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = "SELECT * FROM users WHERE id = %s"
        cursor.execute(query, (user_id,))
        user = cursor.fetchone()
        
        cursor.close()
        conn.close()
        return user
    except mysql.connector.Error as err:
        st.error(f"❌ Error: {err}")
        return None

# initialize session state for user id
if "user_id" not in st.session_state:
    st.session_state.user_id = None

users = get_all_users()

if len(users) == 0:
    st.warning("⚠️ No Users Found. Go To Create User First.")
    st.stop()

st.divider()

# if a user_id comes from List Users, load directly
if st.session_state.user_id and st.session_state.user_id != "":
    # load user directly from ID
    user = get_user_by_id(st.session_state.user_id)
    
    if not user:
        st.error("❌ User Not Found")
        st.session_state.user_id = None
        st.stop()
    
    # check if user is admin
    if user['isAdmin']:
        st.error("❌ Cannot Edit Admin Users")
        st.info("🔒 Admin users are protected and cannot be modified.")
        st.stop()
    
    # show loaded user information
    st.success(f"✅ User Loaded: **{user['name']}** (ID: {st.session_state.user_id})")
    
    # option to change user
    if st.button("🔄 Select Different User"):
        st.session_state.user_id = None
        st.rerun()
    
    st.divider()
    st.subheader("Update Information")
    
    # update form
    with st.form("update_user_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Name", value=user['name'])
            username = st.text_input("Username", value=user['username'])
            age = st.number_input("Age", min_value=0, value=user['age'])
        
        with col2:
            email = st.text_input("Email", value=user['email'])
            phone = st.text_input("Phone", value=user['phone'])
            isAdmin = st.checkbox("Is Admin?", value=bool(user['isAdmin']))
        
        st.divider()
        
        col1, col2 = st.columns(2)
        with col1:
            submit_button = st.form_submit_button("✅ Update User", use_container_width=True, type="primary")
        with col2:
            cancel_button = st.form_submit_button("❌ Cancel", use_container_width=True)
    
    if cancel_button:
        st.session_state.user_id = None
        st.switch_page("pages/2_List_Users.py")
    
    if submit_button:
        # validations
        if not name or not username or not email or not phone:
            st.error("❌ Please Fill In All Fields")
        elif "@" not in email:
            st.error("❌ Please Enter A Valid Email Address")
        else:
            try:
                conn = get_connection()
                cursor = conn.cursor()
                
                query = "UPDATE users SET name = %s, username = %s, email = %s, age = %s, phone = %s, isAdmin = %s WHERE id = %s"
                cursor.execute(query, (name, username, email, age, phone, isAdmin, st.session_state.user_id))
                
                conn.commit()
                cursor.close()
                conn.close()
                
                st.success("✅ User Updated Successfully")
                st.balloons()
                
                # clear session state and redirect
                st.session_state.user_id = None
                st.switch_page("pages/2_List_Users.py")
            except mysql.connector.Error as err:
                if err.errno == 1062:
                    st.error("❌ The Email Or Username Is Already Registered")
                else:
                    st.error(f"❌ Error: {err}")

else:
    # user selector
    st.subheader("Select User To Update")
    
    # create options for selectbox - add empty option at the start
    user_options = [""] + [f"{u['name']} (@{u['username']}) - ID: {u['id']}" for u in users]
    user_ids = [None] + [u['id'] for u in users]
    
    selected_index = st.selectbox(
        "Choose A User:",
        range(len(user_options)),
        format_func=lambda x: "-- Select A User --" if x == 0 else user_options[x],
        key="user_selector"
    )
    
    if selected_index > 0:
        st.session_state.user_id = user_ids[selected_index]
        st.rerun()
    else:
        st.info("ℹ️ Select A User From The Dropdown To Begin Editing")
