import streamlit as st
from utils.auth import login_user, signup_user, check_session
from database.db import get_user_by_email

def show_login():
    """Login page"""
    st.title("🔐 Login")
    
    email = st.text_input("Email", key="login_email")
    password = st.text_input("Password", type="password", key="login_password")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Login", use_container_width=True):
            if not email or not password:
                st.error("Please fill all fields")
            else:
                user = login_user(email, password)
                if user:
                    st.session_state['user_id'] = user['user_id']
                    st.session_state['user_name'] = user['name']
                    st.success("Login successful!")
                    st.session_state.page = "Home"
                    st.rerun()
                else:
                    st.error("Invalid email or password")
    
    with col2:
        if st.button("Create Account", use_container_width=True):
            st.session_state.page = "Register"
            st.rerun()
    
    st.divider()
    st.info("Don't have an account? Click 'Create Account' button above!")


def show_register():
    """Registration page"""
    st.title("✍️ Create Account")
    
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input("Full Name", key="reg_name")
        email = st.text_input("Email", key="reg_email")
        password = st.text_input("Password", type="password", key="reg_password")
        confirm_password = st.text_input("Confirm Password", type="password", key="reg_confirm")
    
    with col2:
        age = st.number_input("Age", min_value=15, max_value=100, value=25, key="reg_age")
        gender = st.selectbox("Gender", ["Male", "Female", "Other"], key="reg_gender")
        height = st.number_input("Height (m)", min_value=1.4, max_value=2.3, value=1.75, step=0.01, key="reg_height")
        weight = st.number_input("Weight (kg)", min_value=30, max_value=200, value=70, key="reg_weight")
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Create Account", use_container_width=True):
            if not all([name, email, password, confirm_password]):
                st.error("Please fill all fields")
            elif password != confirm_password:
                st.error("Passwords do not match")
            elif len(password) < 6:
                st.error("Password must be at least 6 characters")
            else:
                user_id, message = signup_user(name, email, password, age, gender, height, weight)
                if user_id:
                    st.success(message)
                    st.info("Account created! Please login.")
                    st.session_state.page = "Login"
                    st.rerun()
                else:
                    st.error(message)
    
    with col2:
        if st.button("Back to Login", use_container_width=True):
            st.session_state.page = "Login"
            st.rerun()


if __name__ == "__main__":
    if 'page' not in st.session_state:
        st.session_state.page = "Login"
