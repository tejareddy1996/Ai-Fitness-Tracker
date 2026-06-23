import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Streamlit page
st.set_page_config(
    page_title="Fitness AI Planner",
    page_icon="🏋️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 16px;
        font-weight: 600;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'Home'

# Import pages
from pages.home import show_home, show_welcome
from pages.auth import show_login, show_register
from pages.profile import show_profile
from pages.workout import show_workout_planner
from pages.diet import show_diet_planner
from pages.progress import show_progress_tracker
from pages.chatbot import show_chatbot

def create_sidebar():
    """Create navigation sidebar"""
    with st.sidebar:
        st.title("🏋️ Fitness AI")
        st.divider()
        
        # Check if user is logged in
        if 'user_id' in st.session_state:
            st.write(f"**Welcome, {st.session_state.get('user_name', 'User')}!**")
            st.divider()
            
            if st.button("🏠 Home", use_container_width=True, key="nav_home"):
                st.session_state.page = "Home"
                st.rerun()
            
            if st.button("👤 Profile", use_container_width=True, key="nav_profile"):
                st.session_state.page = "Profile"
                st.rerun()
            
            if st.button("💪 Workout Planner", use_container_width=True, key="nav_workout"):
                st.session_state.page = "Workout Planner"
                st.rerun()
            
            if st.button("🍽️ Diet Planner", use_container_width=True, key="nav_diet"):
                st.session_state.page = "Diet Planner"
                st.rerun()
            
            if st.button("📊 Progress Tracker", use_container_width=True, key="nav_progress"):
                st.session_state.page = "Progress Tracker"
                st.rerun()
            
            if st.button("🤖 AI Chatbot", use_container_width=True, key="nav_chatbot"):
                st.session_state.page = "Chatbot"
                st.rerun()
            
            st.divider()
            
            if st.button("🚪 Logout", use_container_width=True, key="nav_logout"):
                del st.session_state['user_id']
                if 'user_name' in st.session_state:
                    del st.session_state['user_name']
                st.session_state.page = "Home"
                st.success("Logged out successfully!")
                st.rerun()
        
        else:
            if st.button("🔐 Login", use_container_width=True, key="nav_login"):
                st.session_state.page = "Login"
                st.rerun()
            
            if st.button("✍️ Sign Up", use_container_width=True, key="nav_signup"):
                st.session_state.page = "Register"
                st.rerun()
        
        st.divider()
        st.write("### About")
        st.info("""
        **Personalized Fitness & Diet Planner**
        
        Transform your fitness journey with AI-powered personalized workouts and meal plans!
        
        Made with ❤️ for fitness enthusiasts
        """)


def main():
    """Main application"""
    create_sidebar()
    
    # Page routing
    if st.session_state.page == "Home":
        show_home()
    elif st.session_state.page == "Login":
        show_login()
    elif st.session_state.page == "Register":
        show_register()
    elif st.session_state.page == "Profile":
        show_profile()
    elif st.session_state.page == "Workout Planner":
        show_workout_planner()
    elif st.session_state.page == "Diet Planner":
        show_diet_planner()
    elif st.session_state.page == "Progress Tracker":
        show_progress_tracker()
    elif st.session_state.page == "Chatbot":
        show_chatbot()
    else:
        show_home()


if __name__ == "__main__":
    main()
