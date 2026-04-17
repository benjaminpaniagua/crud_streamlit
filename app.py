import streamlit as st
from database import init_database, login_admin

# configure page
st.set_page_config(page_title="Admin CRUD System", layout="wide", initial_sidebar_state="collapsed")

# initialize the database when the app starts
init_database()

# initialize session state for authentication
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
    st.session_state.admin_username = None

# if not authenticated, show login page
if not st.session_state.authenticated:
    # center the login form
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("# 🔐 Admin Login")
        st.markdown("---")
        
        with st.form("login_form"):
            st.write("Enter Your Admin Credentials To Access The System")
            
            username = st.text_input("Username", placeholder="Enter Your Username")
            password = st.text_input("Password", type="password", placeholder="Enter Your Password")
            
            col1, col2 = st.columns(2)
            with col1:
                submit = st.form_submit_button("Login", use_container_width=True, type="primary")
            with col2:
                st.form_submit_button("Reset", use_container_width=True)
        
        st.markdown("---")
        st.caption("💡 Default Credentials: username=admin, password=admin123")
        
        # process login
        if submit:
            if not username or not password:
                st.error("❌ Please Enter Username And Password")
            else:
                success, result = login_admin(username, password)
                
                if success:
                    st.session_state.authenticated = True
                    st.session_state.admin_username = username
                    st.success(f"✅ Welcome Back, {username}!")
                    st.balloons()
                    st.rerun()
                else:
                    st.error(f"❌ Login Failed: {result}")

else:
    # authenticated user - show main app
    
    # sidebar with logout button and admin info
    with st.sidebar:
        st.markdown("### 👨‍💼 Admin Panel")
        st.write(f"**Logged As:** {st.session_state.admin_username}")
        
        st.divider()
        
        if st.button("🚪 Logout", use_container_width=True, type="secondary"):
            st.session_state.authenticated = False
            st.session_state.admin_username = None
            st.rerun()
    
    # main page
    st.title("CRUD User Management System 👥")
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("📋 Manage All Users In The System")
    
    st.markdown("""
    ### 📖 How To Use
    
    Use The Sidebar To Navigate:
    - **Create User** - Add New Users To The System
    - **List Users** - View All Users And Manage Them
    - **Update User** - Edit User Information
    - **Delete User** - Remove Users
    
    You Are Logged In As An Admin And Can Perform All Operations.
    """)