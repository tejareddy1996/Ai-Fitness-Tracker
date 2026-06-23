import streamlit as st
from ai.diet_generator import generate_diet_plan, get_food_alternatives, get_meal_prep_guide
from database.db import get_user_by_id, save_diet_plan, get_user_diet_plan
from utils.calculators import calculate_bmi, calculate_bmr, calculate_daily_calories
import pandas as pd

def show_diet_planner():
    """Diet Planner page"""
    
    if 'user_id' not in st.session_state:
        st.error("Please login to continue")
        return
    
    user_id = st.session_state['user_id']
    user = get_user_by_id(user_id)
    
    st.title("🍽️ Diet Planner")
    
    # Calculate daily calories
    bmr = calculate_bmr(user['weight'], user['height'], user['age'], user['gender'])
    daily_calories = calculate_daily_calories(bmr, user['activity_level'])
    
    tabs = st.tabs(["Generate Plan", "View Plan", "Meal Prep", "Food Alternatives"])
    
    # Tab 1: Generate Diet Plan
    with tabs[0]:
        st.subheader("🤖 Generate AI Diet Plan")
        
        if st.button("Generate 7-Day Diet Plan"):
            with st.spinner("Generating personalized diet plan..."):
                user_profile = {
                    'age': user['age'],
                    'weight': user['weight'],
                    'height': user['height'],
                    'fitness_goal': user['fitness_goal'],
                    'food_preference': user['food_preference'],
                    'budget': user['budget'],
                    'daily_calories': daily_calories
                }
                
                diet_data = generate_diet_plan(user_profile)
                
                if diet_data:
                    st.session_state['generated_diet'] = diet_data
                    st.success("Diet plan generated successfully!")
                    st.rerun()
        
        # Display generated diet
        if 'generated_diet' in st.session_state:
            st.divider()
            st.subheader("Generated Diet Plan")
            
            diet_data = st.session_state['generated_diet']
            
            if 'diet_plan' in diet_data:
                for day_plan in diet_data['diet_plan']:
                    with st.expander(f"📅 {day_plan.get('day', 'Day')} - {day_plan.get('total_daily_calories', 'N/A')} cal"):
                        meals = day_plan.get('meals', [])
                        
                        for meal in meals:
                            st.write(f"### {meal.get('meal_type', 'Meal')} - {meal.get('time', '')}")
                            
                            foods = meal.get('foods', [])
                            for food in foods:
                                col1, col2, col3 = st.columns([2, 1, 1])
                                with col1:
                                    st.write(f"• {food.get('name', 'Food')}")
                                with col2:
                                    st.write(f"{food.get('calories', 0)} cal")
                                with col3:
                                    st.write(f"P:{food.get('protein', 0)}g")
                            
                            st.write(f"**Meal Total:** {meal.get('total_calories', 0)} cal | Cost: ₹{meal.get('cost', 0)}")
                            st.divider()
            else:
                st.info(diet_data.get('raw_response', 'Generated diet plan'))
            
            if st.button("💾 Save Diet Plan"):
                st.success("Diet plan saved successfully!")
    
    # Tab 2: View Saved Diet Plan
    with tabs[1]:
        st.subheader("📋 Your Saved Diet Plans")
        
        diet_plans = get_user_diet_plan(user_id)
        
        if diet_plans:
            df = pd.DataFrame(diet_plans)
            
            meal_types = df['meal_type'].unique()
            
            for meal_type in ['Breakfast', 'Lunch', 'Dinner', 'Snack']:
                if meal_type in meal_types:
                    meal_data = df[df['meal_type'] == meal_type]
                    
                    with st.expander(f"🍴 {meal_type}"):
                        for _, diet in meal_data.iterrows():
                            col1, col2, col3, col4 = st.columns(4)
                            
                            with col1:
                                st.write(f"**{diet['food_item']}**")
                            with col2:
                                st.write(f"{diet['calories']} cal")
                            with col3:
                                st.write(f"P:{diet['protein']}g C:{diet['carbs']}g")
                            with col4:
                                st.write(f"F:{diet['fats']}g")
        else:
            st.info("No saved diet plans yet. Generate one to get started!")
    
    # Tab 3: Meal Preparation Guide
    with tabs[2]:
        st.subheader("👨‍🍳 Meal Preparation Guide")
        
        meal_name = st.text_input("Enter meal name", key="meal_lookup")
        
        if st.button("Get Preparation Guide"):
            if meal_name:
                with st.spinner(f"Fetching guide for {meal_name}..."):
                    guide = get_meal_prep_guide(meal_name)
                    if guide:
                        st.write(guide)
            else:
                st.warning("Please enter a meal name")
    
    # Tab 4: Food Alternatives
    with tabs[3]:
        st.subheader("🔄 Find Food Alternatives")
        
        col1, col2 = st.columns(2)
        
        with col1:
            food_name = st.text_input("Enter food name", key="food_lookup")
        
        with col2:
            restriction = st.text_input("Any restrictions?", key="food_restriction", placeholder="e.g., Allergies, dislikes")
        
        if st.button("Find Alternatives"):
            if food_name:
                with st.spinner(f"Finding alternatives for {food_name}..."):
                    alternatives = get_food_alternatives(food_name, restriction)
                    if alternatives:
                        st.write(alternatives)
            else:
                st.warning("Please enter a food name")


if __name__ == "__main__":
    show_diet_planner()
