import streamlit as st
import mysql.connector
from database import get_connection

# check if user is authenticated as admin
if not st.session_state.get("authenticated", False):
    st.error("❌ You Must Be Logged In As Admin To Access This Page")
    st.stop()

# configure page layout
st.set_page_config(page_title="Delete User", layout="wide")
st.title("🗑️ Delete User")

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
    st.warning("⚠️ No Users Found.")
    st.stop()

st.divider()

# if a user_id comes from List Users, show confirmation directly
if st.session_state.user_id and st.session_state.user_id != "":
    # load user directly from ID
    user = get_user_by_id(st.session_state.user_id)
    
    if not user:
        st.error("❌ User Not Found")
        st.session_state.user_id = None
        st.stop()
    
    # check if user is admin
    if user['isAdmin']:
        st.error("❌ Cannot Delete Admin Users")
        st.info("🔒 Admin users are protected and cannot be deleted.")
        st.stop()
    
    st.warning("⚠️ This Action Cannot Be Undone!", icon="⚠️")
    st.write(f"Are You Sure You Want To Delete This User?")
    
    # show user information
    with st.container(border=True):
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Name:** {user['name']}")
            st.write(f"**Username:** {user['username']}")
            st.write(f"**Email:** {user['email']}")
        with col2:
            st.write(f"**Age:** {user['age']}")
            st.write(f"**Phone:** {user['phone']}")
            st.write(f"**Admin:** {'✅ Yes' if user['isAdmin'] else '❌ No'}")
    
    st.divider()
    
    # confirmation buttons
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🗑️ Delete User", use_container_width=True, type="primary"):
            try:
                conn = get_connection()
                cursor = conn.cursor()
                
                query = "DELETE FROM users WHERE id = %s"
                cursor.execute(query, (st.session_state.user_id,))
                
                conn.commit()
                cursor.close()
                conn.close()
                
                st.success("✅ User Deleted Successfully")
                
                # clear session state and redirect
                st.session_state.user_id = None
                st.switch_page("pages/2_List_Users.py")
            except mysql.connector.Error as err:
                st.error(f"❌ Error: {err}")
    
    with col2:
        if st.button("❌ Cancel", use_container_width=True):
            st.session_state.user_id = None
            st.switch_page("pages/2_List_Users.py")

else:
    # user selector
    st.subheader("Select User To Delete")
    
    # create options for selectbox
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
        st.info("ℹ️ Select A User From The Dropdown To Delete")
