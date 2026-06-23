"""Authentication utilities"""
import bcrypt
import hashlib
import streamlit as st
from database.db import get_user_by_email, register_user


def hash_password(password):
    """Hash password using bcrypt"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')


def verify_password(password, password_hash):
    """Verify password"""
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))


def login_user(email, password):
    """Authenticate user"""
    user = get_user_by_email(email)
    
    if user and verify_password(password, user['password']):
        return user
    return None


def signup_user(name, email, password, age, gender, height, weight):
    """Register new user"""
    if get_user_by_email(email):
        return None, "Email already exists"
    
    password_hash = hash_password(password)
    result = register_user(name, email, password_hash, age, gender, height, weight)
    
    if result:
        return result, "Registration successful"
    return None, "Registration failed"


def check_session():
    """Check if user is logged in"""
    if 'user_id' not in st.session_state:
        st.error("Please login to continue")
        st.stop()


def logout():
    """Logout user"""
    if 'user_id' in st.session_state:
        del st.session_state['user_id']
    if 'user_name' in st.session_state:
        del st.session_state['user_name']
    st.success("Logged out successfully")
    st.rerun()
