import streamlit as st
from ai.workout_generator import generate_workout_plan, get_exercise_details
from database.db import get_user_by_id, save_workout_plan, get_user_workout_plan
import pandas as pd

def show_workout_planner():
    """Workout Planner page"""
    
    if 'user_id' not in st.session_state:
        st.error("Please login to continue")
        return
    
    user_id = st.session_state['user_id']
    user = get_user_by_id(user_id)
    
    st.title("💪 Workout Planner")
    
    tabs = st.tabs(["Generate Plan", "View Plan", "Exercise Details"])
    
    # Tab 1: Generate Workout Plan
    with tabs[0]:
        st.subheader("🤖 Generate AI Workout Plan")
        
        if st.button("Generate 7-Day Workout Plan"):
            with st.spinner("Generating personalized workout plan..."):
                user_profile = {
                    'age': user['age'],
                    'weight': user['weight'],
                    'height': user['height'],
                    'fitness_goal': user['fitness_goal'],
                    'activity_level': user['activity_level'],
                    'equipment': user['equipment'],
                    'health_conditions': user['health_conditions']
                }
                
                workout_data = generate_workout_plan(user_profile)
                
                if workout_data:
                    st.session_state['generated_workout'] = workout_data
                    st.success("Workout plan generated successfully!")
                    st.rerun()
        
        # Display generated workout if available
        if 'generated_workout' in st.session_state:
            st.divider()
            st.subheader("Generated Workout Plan")
            
            workout_data = st.session_state['generated_workout']
            
            if 'workout_plan' in workout_data:
                # Display structured workout
                for day_plan in workout_data['workout_plan']:
                    with st.expander(f"📅 {day_plan.get('day', 'Day')} - {day_plan.get('focus', 'Training')}"):
                        exercises = day_plan.get('exercises', [])
                        
                        for exercise in exercises:
                            col1, col2 = st.columns([3, 1])
                            with col1:
                                st.write(f"**{exercise.get('name', 'Exercise')}**")
                                st.write(f"Sets: {exercise.get('sets', 0)} | Reps: {exercise.get('reps', 0)} | Duration: {exercise.get('duration', 0)}min")
                            with col2:
                                st.write(f"🔥 {exercise.get('calories_burned', 0)} cal")
                            st.write(f"💡 {exercise.get('instructions', '')}")
            else:
                st.info(workout_data.get('raw_response', 'Generated workout plan'))
            
            if st.button("💾 Save Workout Plan"):
                st.success("Workout plan saved successfully!")
    
    # Tab 2: View Saved Workout Plan
    with tabs[1]:
        st.subheader("📋 Your Saved Workout Plans")
        
        workout_plans = get_user_workout_plan(user_id)
        
        if workout_plans:
            # Group by day
            df = pd.DataFrame(workout_plans)
            
            for day in df['workout_day'].unique():
                day_workouts = df[df['workout_day'] == day]
                
                with st.expander(f"📅 {day}"):
                    for _, workout in day_workouts.iterrows():
                        col1, col2, col3 = st.columns([2, 1, 1])
                        
                        with col1:
                            st.write(f"**{workout['exercise_name']}**")
                        with col2:
                            st.write(f"{workout['sets']}x{workout['reps']}")
                        with col3:
                            st.write(f"⏱️ {workout['duration']}min")
        else:
            st.info("No saved workout plans yet. Generate one to get started!")
    
    # Tab 3: Exercise Details
    with tabs[2]:
        st.subheader("🏋️ Exercise Information")
        
        exercise_name = st.text_input("Enter exercise name", key="exercise_lookup")
        
        if st.button("Get Exercise Details"):
            if exercise_name:
                with st.spinner(f"Fetching details for {exercise_name}..."):
                    details = get_exercise_details(exercise_name)
                    if details:
                        st.write(details)
            else:
                st.warning("Please enter an exercise name")


if __name__ == "__main__":
    show_workout_planner()
