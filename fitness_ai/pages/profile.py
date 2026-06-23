import streamlit as st
from database.db import get_user_by_id, update_user_profile
from utils.calculators import calculate_bmi, calculate_bmr, calculate_daily_calories, calculate_macros

def show_profile():
    """User Profile page"""
    
    if 'user_id' not in st.session_state:
        st.error("Please login to continue")
        return
    
    user_id = st.session_state['user_id']
    user = get_user_by_id(user_id)
    
    if not user:
        st.error("User not found")
        return
    
    st.title(f"👤 {user['name']}'s Profile")
    
    st.divider()
    
    # Edit Profile
    st.subheader("📝 Edit Profile")
    
    col1, col2 = st.columns(2)
    
    with col1:
        new_age = st.number_input("Age", min_value=15, max_value=100, value=user['age'], key="profile_age")
        new_height = st.number_input("Height (m)", min_value=1.4, max_value=2.3, value=user['height'], step=0.01, key="profile_height")
        new_weight = st.number_input("Weight (kg)", min_value=30, max_value=200, value=user['weight'], key="profile_weight")
    
    with col2:
        new_fitness_goal = st.selectbox("Fitness Goal", 
            ["Lose Weight", "Maintain Weight", "Gain Muscle", "Build Endurance", "General Fitness"],
            index=0 if not user['fitness_goal'] else ["Lose Weight", "Maintain Weight", "Gain Muscle", "Build Endurance", "General Fitness"].index(user['fitness_goal']),
            key="profile_goal"
        )
        new_activity_level = st.selectbox("Activity Level",
            ["Sedentary", "Moderate", "Active", "Very Active"],
            index=1 if not user['activity_level'] else ["Sedentary", "Moderate", "Active", "Very Active"].index(user['activity_level']),
            key="profile_activity"
        )
        new_food_preference = st.selectbox("Food Preference",
            ["Vegetarian", "Non-Vegetarian", "Vegan", "Pescatarian"],
            index=0 if not user['food_preference'] else ["Vegetarian", "Non-Vegetarian", "Vegan", "Pescatarian"].index(user['food_preference']),
            key="profile_food"
        )
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        new_budget = st.number_input("Daily Food Budget (₹)", min_value=50, max_value=1000, value=user['budget'] or 200, key="profile_budget")
        new_equipment = st.text_area("Available Equipment", value=user['equipment'] or "Bodyweight", key="profile_equipment")
    
    with col2:
        new_health_conditions = st.text_area("Health Conditions", value=user['health_conditions'] or "None", key="profile_health")
    
    st.divider()
    
    if st.button("💾 Save Profile", use_container_width=True):
        update_user_profile(user_id,
            age=new_age,
            height=new_height,
            weight=new_weight,
            fitness_goal=new_fitness_goal,
            activity_level=new_activity_level,
            food_preference=new_food_preference,
            budget=new_budget,
            equipment=new_equipment,
            health_conditions=new_health_conditions
        )
        st.success("Profile updated successfully!")
        st.rerun()
    
    st.divider()
    
    # Health Metrics
    st.subheader("📊 Health Metrics")
    
    bmi = calculate_bmi(new_weight, new_height)
    bmr = calculate_bmr(new_weight, new_height, new_age, user['gender'])
    daily_calories = calculate_daily_calories(bmr, new_activity_level)
    macros = calculate_macros(daily_calories, "balanced")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("BMI", f"{bmi}", help="Body Mass Index")
    with col2:
        st.metric("BMR", f"{bmr} cal", help="Basal Metabolic Rate")
    with col3:
        st.metric("Daily Calories", f"{daily_calories} cal", help="Total Daily Energy Expenditure")
    with col4:
        st.metric("Activity", new_activity_level)
    
    st.divider()
    
    # Macronutrient Breakdown
    st.subheader("🥗 Recommended Macronutrients (Daily)")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Protein", f"{macros['protein']:.0f}g", help="Important for muscle building")
    with col2:
        st.metric("Carbs", f"{macros['carbs']:.0f}g", help="Energy source")
    with col3:
        st.metric("Fats", f"{macros['fats']:.0f}g", help="Hormone production")


if __name__ == "__main__":
    show_profile()
