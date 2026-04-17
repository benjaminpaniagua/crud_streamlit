import streamlit as st
import mysql.connector
from database import get_connection

# check if user is authenticated as admin
if not st.session_state.get("authenticated", False):
    st.error("❌ You Must Be Logged In As Admin To Access This Page")
    st.stop()

# configure page layout
st.set_page_config(page_title="List Users", layout="wide")
st.title("👥 List Users")

# function to get all users from database
def get_all_users():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = "SELECT id, name, username, email, age, phone, isAdmin FROM users ORDER BY id DESC"
        cursor.execute(query)
        users = cursor.fetchall()
        
        cursor.close()
        conn.close()
        return users
    except mysql.connector.Error as err:
        st.error(f"❌ Error: {err}")
        return []

# get all users from database
users = get_all_users()

# if no users exist, show message
if len(users) == 0:
    st.info("📭 No Users Registered Yet. Go To Create User To Add One.")
else:
    # show total number of users
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        st.metric("Total Users", len(users))
    
    st.divider()
    
    # display each user in a container with edit and delete buttons
    for idx, user in enumerate(users, 1):
        with st.container(border=True):
            # show user information in rows
            col1, col2, col3, col4, col5 = st.columns([2, 2, 2.5, 1.5, 0.8])
            
            with col1:
                st.write(f"**👤 {user['name']}**")
                st.caption(f"@{user['username']}")
            
            with col2:
                st.write(f"**📧 Email**")
                st.caption(user['email'])
            
            with col3:
                age_phone = f"**Age:** {user['age']} | **Phone:** {user['phone']}"
                st.write(age_phone)
            
            with col4:
                admin_status = "✅ Admin" if user['isAdmin'] else "❌ User"
                st.write(admin_status)
            
            with col5:
                pass
            
            st.divider()
            
            # action buttons for edit and delete
            col1, col2, col3, col4, col5 = st.columns([2, 2, 2.5, 1.5, 0.8])
            
            with col5:
                if user['isAdmin']:
                    # admin users cannot be edited or deleted
                    st.write("🔒 Admin")
                else:
                    action_col1, action_col2 = st.columns(2)
                    with action_col1:
                        # button to edit user
                        if st.button("✏️", key=f"edit_{user['id']}", use_container_width=True):
                            st.session_state.user_id = user['id']
                            st.switch_page("pages/3_Update_User.py")
                    with action_col2:
                        # button to delete user
                        if st.button("🗑️", key=f"delete_{user['id']}", use_container_width=True):
                            st.session_state.user_id = user['id']
                            st.switch_page("pages/4_Delete_User.py")