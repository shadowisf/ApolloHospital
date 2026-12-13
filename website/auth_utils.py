import hmac
from functools import wraps
from flask import session, flash, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector

#database
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'apollo_hms',
}

def check_password(stored, password):
    # Accounts made before passwords were hashed still hold plain text.
    if stored.startswith(('scrypt:', 'pbkdf2:')):
        return check_password_hash(stored, password)
    return hmac.compare_digest(stored.encode(), password.encode())

def role_required(*user_types):
    # Only lets in someone logged in as one of the given user types.
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if session.get('user_type') not in user_types:
                flash("please log in to view that page.")
                return redirect(url_for('auth.login'))
            return view(*args, **kwargs)
        return wrapped
    return decorator

def authenticate_receptionist(username, password):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM receptionist_user WHERE username = %s"
        values = (username,)
        cursor.execute(query, values)
        user = cursor.fetchone()
        if user and check_password(user['password'], password):
            session.clear()
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['user_type'] = 'receptionist'
            return user
        return None
    except mysql.connector.Error as err:
        print("Error:", err)
        return None
    finally:
        cursor.close()
        conn.close()

def register_receptionist(username, email, password):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        insert_query = "INSERT INTO receptionist_user (username, email, password) VALUES (%s, %s, %s)"
        values = (username, email, generate_password_hash(password))
        cursor.execute(insert_query, values)
        conn.commit()
        return True
    except mysql.connector.Error as err:
        print("Error:", err)
        return False
    finally:
        cursor.close()
        conn.close()

def authenticate_doctor(username, password):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM doctor_user WHERE username = %s"
        values = (username,)
        cursor.execute(query, values)
        user = cursor.fetchone()
        if user and check_password(user['password'], password):
            session.clear()
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['user_type'] = 'doctor'
            return user
        return None
    except mysql.connector.Error as err:
        print("Error ", err)
        return False
    finally:
        cursor.close()
        conn.close()

def register_doctor(username, email, password):   
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        insert_query = "INSERT INTO doctor_user (username, email, password) VALUES (%s, %s, %s)"
        values = (username, email, generate_password_hash(password))
        cursor.execute(insert_query, values)
        conn.commit()
        return True
    except mysql.connector.Error as err:
        print("Error ", err)
        return False
    finally:
        cursor.close()
        conn.close()

def authenticate_staff(username, password):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM staff_user WHERE username = %s"
        values = (username,)
        cursor.execute(query, values)
        user = cursor.fetchone()
        if user and check_password(user['password'], password):
            session.clear()
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['user_type'] = 'staff'
            return user
        return None
    except mysql.connector.Error as err:
        print("Error ", err)
        return False
    finally:
        cursor.close()
        conn.close()

def register_staff(username, email, password):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        insert_query = "INSERT INTO staff_user (username, email, password) VALUES (%s, %s, %s)"
        values = (username, email, generate_password_hash(password))
        cursor.execute(insert_query, values)
        conn.commit()
        return True
    except mysql.connector.Error as err:
        print("Error ", err)
        return False
    finally:
        cursor.close()
        conn.close()

