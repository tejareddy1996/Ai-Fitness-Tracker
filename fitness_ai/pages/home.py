import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from database.db import get_user_by_id, get_user_progress
from utils.calculators import calculate_bmi, get_bmi_category
from ai.chatbot import get_daily_fitness_tip

def show_home():
    """Home page - Dashboard"""
    
    # Check if user is logged in
    if 'user_id' not in st.session_state:
        show_welcome()
        return
    
    user_id = st.session_state['user_id']
    user = get_user_by_id(user_id)
    
    st.title("🏋️ Fitness AI Dashboard")
    
    # User greeting
    col1, col2 = st.columns([3, 1])
    with col1:
        st.write(f"Welcome back, **{user['name']}**! 👋")
    with col2:
        if st.button("Logout", key="logout_btn"):
            del st.session_state['user_id']
            del st.session_state['user_name']
            st.rerun()
    
    st.divider()
    
    # Quick Stats
    st.subheader("📊 Quick Stats")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        bmi = calculate_bmi(user['weight'], user['height'])
        st.metric("BMI", f"{bmi}", help=get_bmi_category(bmi))
    
    with col2:
        st.metric("Weight", f"{user['weight']} kg")
    
    with col3:
        st.metric("Height", f"{user['height']} m")
    
    with col4:
        st.metric("Age", f"{user['age']} years")
    
    st.divider()
    
    # Progress Chart
    st.subheader("📈 Weight Progress (Last 30 Days)")
    
    progress_data = get_user_progress(user_id, days=30)
    
    if progress_data:
        df = pd.DataFrame(progress_data)
        df['date_recorded'] = pd.to_datetime(df['date_recorded'])
        
        fig = px.line(df, x='date_recorded', y='weight',
                      title="Weight Trend",
                      labels={'date_recorded': 'Date', 'weight': 'Weight (kg)'},
                      markers=True)
        fig.update_layout(hovermode='x unified')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No progress data yet. Start logging your weight!")
    
    st.divider()
    
    # Daily Tip
    st.subheader("💡 Daily Fitness Tip")
    try:
        tip = get_daily_fitness_tip()
        st.info(tip)
    except:
        st.info("Unlock premium tips by connecting to AI services")
    
    st.divider()
    
    # Quick Actions
    st.subheader("⚡ Quick Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📋 View Workout Plan", use_container_width=True):
            st.session_state.page = "Workout Planner"
            st.rerun()
    
    with col2:
        if st.button("🍽️ View Diet Plan", use_container_width=True):
            st.session_state.page = "Diet Planner"
            st.rerun()
    
    with col3:
        if st.button("📱 Track Progress", use_container_width=True):
            st.session_state.page = "Progress Tracker"
            st.rerun()


def show_welcome():
    """Welcome page for non-logged-in users"""
    st.title("🏋️ Personalized Fitness & Diet AI Planner")
    
    st.write("""
    ### Welcome to Your Personal AI Fitness Coach!
    
    Transform your fitness journey with AI-powered personalized:
    - 💪 **Workout Plans** - Tailored to your goals and equipment
    - 🍽️ **Diet Plans** - Customized meals within your budget
    - 📊 **Progress Tracking** - Visual analytics of your transformation
    - 🤖 **AI Fitness Assistant** - 24/7 guidance and motivation
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔐 Login", use_container_width=True, key="login_home"):
            st.session_state.page = "Login"
            st.rerun()
    
    with col2:
        if st.button("✍️ Sign Up", use_container_width=True, key="signup_home"):
            st.session_state.page = "Register"
            st.rerun()
    
    st.divider()
    st.write("### Features")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.write("✅ AI Workout Generator\n✅ BMI & Calorie Calculator\n✅ Progress Analytics")
    with col2:
        st.write("✅ Personalized Diet Plans\n✅ Budget-Friendly Meals\n✅ Nutrition Tracking")
    with col3:
        st.write("✅ AI Fitness Coach\n✅ Weekly Reports\n✅ Goal Tracking")


if __name__ == "__main__":
    if 'page' not in st.session_state:
        st.session_state.page = 'Home'
    
    show_home()
