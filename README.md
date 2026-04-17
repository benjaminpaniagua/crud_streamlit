# CRUD User Management System

A complete user management application built with **Streamlit** and **MySQL**. This system provides a user-friendly interface for creating, reading, updating, and deleting user records with secure password hashing and database initialization.

## ✨ Features

- ✅ **Admin Login** - Secure Authentication With Bcrypt Password Hashing
- ✅ **Protected Admin Access** - Only Users With isAdmin=1 Can Login
- ✅ **Create Users** - Register New Users With Secure Password Encryption Using Bcrypt
- ✅ **Read Users** - View All Registered Users In A Clean, Organized List
- ✅ **Update Users** - Edit User Information With Automatic Data Loading (Not Available For Admin Users)
- ✅ **Delete Users** - Remove Users With Confirmation Dialog (Not Available For Admin Users)
- ✅ **Admin Protection** - Admin Users Cannot Be Edited Or Deleted
- ✅ **Automatic Database Setup** - Database And Tables Are Created Automatically On First Run
- ✅ **Session Management** - User-Friendly Navigation Between Pages
- ✅ **Security** - Password Hashing With Bcrypt For Data Protection
- ✅ **Responsive Design** - Clean And Modern User Interface

## 📋 Requirements

- Python 3.9 or higher
- MySQL Server 5.7 or higher
- Virtual environment (recommended)

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/benjaminpaniagua/crud_streamlit.git
cd crud_streamlit
```

### 2. Create and activate virtual environment
```bash
# Using venv
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Or using uv (if installed)
uv venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install streamlit mysql-connector-python bcrypt python-dotenv
```

Or if using `uv`:
```bash
uv add streamlit mysql-connector-python bcrypt python-dotenv
```

### 4. Configure environment variables
Create a `.env` file in the project root:
```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=crud_streamlit
```

Replace `your_password` with your MySQL root password.

## 🏃 Running the Application

Start the Streamlit application:
```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`

### Default Admin Credentials

The first time you run the app, a default admin user is created:

| Field | Value |
|-------|-------|
| **Username** | `admin` |
| **Password** | `admin123` |

> ⚠️ Change these credentials in production for security

For more information about the login system, see [LOGIN_GUIDE.md](LOGIN_GUIDE.md)

## 📁 Project Structure

```
crud_streamlit/
├── app.py                      # Main application entry point
├── database.py                 # Database connection and initialization
├── .env                        # Environment variables (create this)
├── .gitignore                  # Git ignore rules
├── pyproject.toml              # Project dependencies
├── README.md                   # This file
└── pages/
    ├── 1_Create_User.py       # Create new users
    ├── 2_List_Users.py        # View all users
    ├── 3_Update_User.py       # Edit user information
    └── 4_Delete_User.py       # Delete users
```

## 🎯 Usage Guide

### Main Page (app.py)
- Displays welcome message
- Initializes database automatically
- Navigate to other pages using the sidebar

### Create User (1_Create_User.py)
1. Fill in all required fields (Name, Username, Email, Password)
2. Confirm your password
3. Enter age and phone number
4. Click "Create User" button
5. User is saved with encrypted password

### List Users (2_List_Users.py)
1. View All Registered Users
2. See Total User Count
3. For Regular Users:
   - Edit User: Click ✏️ Button
   - Delete User: Click 🗑️ Button
4. For Admin Users:
   - Shows 🔒 Admin Badge
   - Edit And Delete Buttons Disabled (Protected)
5. Users Are Displayed In Organized Containers

### Update User (3_Update_User.py)
**Option 1: From List Users**
- Click ✏️ Button Next To User (Only Available For Non-Admin Users)
- Data Loads Automatically
- Edit Fields And Click "Update User"

**Option 2: Direct Access**
- Select User From Dropdown
- Admin Users Cannot Be Selected For Editing
- Make Changes And Update

### Delete User (4_Delete_User.py)
**Option 1: From List Users**
- Click 🗑️ Button Next To User (Only Available For Non-Admin Users)
- Review User Information
- Confirm Deletion

**Option 2: Direct Access**
- Select User From Dropdown
- Admin Users Cannot Be Selected For Deletion
- Review User Information
- Confirm Deletion

## 🔐 Security Features

- **Password Hashing**: All Passwords Are Encrypted Using Bcrypt
- **Admin Protection**: Admin Users Cannot Be Edited Or Deleted
- **Admin Authentication**: Only Users With isAdmin=1 Can Access The Admin Panel
- **Database Validation**: Email And Username Uniqueness Enforced
- **Input Validation**: All User Inputs Are Validated Before Database Insertion
- **Environment Variables**: Sensitive Data Stored In `.env` File (Not In Code)
- **Session Management**: User Sessions Are Protected And Can Be Logged Out

## 🛠️ Technology Stack

| Technology | Purpose |
|-----------|---------|
| **Streamlit** | Web application framework |
| **MySQL** | Database management |
| **Python** | Programming language |
| **bcrypt** | Password encryption |
| **python-dotenv** | Environment variables |
| **mysql-connector-python** | MySQL driver |

## 📝 Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    age INT,
    phone VARCHAR(20),
    isAdmin BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Notes:**
- `isAdmin = 1`: User Can Login To Admin Panel
- `isAdmin = 0`: Regular User (Cannot Login Or Be Protected From Edit/Delete)
- Only One Table Is Used For Both Admin And Regular Users
- Default Admin User Created On First Run:
  - **Username**: admin
  - **Password**: admin123 (hashed with bcrypt)
  - **isAdmin**: 1

## 🚨 Common Issues

### Issue: "Failed to authenticate to git remote"
**Solution**: Use a Personal Access Token instead of password for GitHub authentication

### Issue: "Unknown column 'age' in field list"
**Solution**: Delete your database and restart the app
```bash
mysql -u root -p -e "DROP DATABASE crud_streamlit;"
streamlit run app.py
```

### Issue: Cannot connect to MySQL
**Solution**: Check your `.env` file credentials
```bash
mysql -h localhost -u root -p  # Test connection
```

## 📚 API/Functions Reference

### database.py

```python
get_connection()
# Returns a MySQL connection object

init_database()
# Creates database and users table if they don't exist
```

### Pages
Each page contains specific form handling and validation logic for its functionality.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

**Benjamín Paniagua**

## 📞 Support

For issues or questions, please open an issue on GitHub or contact the project maintainer.

## 🎓 Learning Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [MySQL Documentation](https://dev.mysql.com/doc/)
- [Bcrypt Security](https://github.com/pyca/bcrypt)
- [Python Best Practices](https://pep8.org/)

---

**Last Updated**: April 2026
