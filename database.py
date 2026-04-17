import mysql.connector
import os
from dotenv import load_dotenv
import bcrypt

# load environment variables from .env file
load_dotenv()

# function to connect to database
def get_connection():
    """create and return a connection to the database"""
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

# function to hash passwords securely
def hash_password(password):
    """encrypt password using bcrypt"""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode(), salt)

# function to verify passwords
def verify_password(password, hashed):
    """check if password matches hashed password."""
    if isinstance(hashed, str):
        hashed = hashed.encode()
    return bcrypt.checkpw(password.encode(), hashed)

# function to initialize database and tables
def init_database():
    """create database and tables if they do not exist"""
    try:
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )
        cursor = conn.cursor()
        
        # create the database if not exists
        db_name = os.getenv("DB_NAME")
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        
        cursor.close()
        conn.close()
        
        # connect to database and create tables
        conn = get_connection()
        cursor = conn.cursor()
        
        # create users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100) NOT NULL,
                username VARCHAR(100) UNIQUE NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                age INT,
                phone VARCHAR(20),
                isAdmin BOOLEAN DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        
        # create default admin user if not exists
        cursor.execute("SELECT COUNT(*) FROM users WHERE username = %s AND isAdmin = 1", ("admin",))
        if cursor.fetchone()[0] == 0:
            default_password = hash_password("admin123")
            cursor.execute(
                "INSERT INTO users (name, username, email, password, age, phone, isAdmin) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                ("Admin User", "admin", "admin@crud.local", default_password, 0, "0000000000", True)
            )
            conn.commit()
            print("✅ default admin created: username=admin, password=admin123")
        
        cursor.close()
        conn.close()
        
        print("✅ database initialized successfully")
    except mysql.connector.Error as err:
        print(f"❌ error initializing database: {err}")

# function to login admin
def login_admin(username, password):
    """verify admin credentials from users table."""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM users WHERE username = %s AND isAdmin = 1", (username,))
        admin = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        if admin:
            if verify_password(password, admin['password']):
                return True, admin
            else:
                return False, "incorrect password"
        else:
            return False, "admin not found"
    except mysql.connector.Error as err:
        return False, f"error: {err}"