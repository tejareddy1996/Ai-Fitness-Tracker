import streamlit as st
from database.db import get_user_by_id, log_progress, get_user_progress
import pandas as pd
import plotly.express as px
from datetime import datetime

def show_progress_tracker():
    """Progress Tracking page"""
    
    if 'user_id' not in st.session_state:
        st.error("Please login to continue")
        return
    
    user_id = st.session_state['user_id']
    user = get_user_by_id(user_id)
    
    st.title("📊 Progress Tracker")
    
    tabs = st.tabs(["Log Progress", "View Analytics", "Progress History"])
    
    # Tab 1: Log Daily Progress
    with tabs[0]:
        st.subheader("📝 Log Today's Progress")
        
        col1, col2 = st.columns(2)
        
        with col1:
            weight = st.number_input("Current Weight (kg)", min_value=30, max_value=200, value=user['weight'], step=0.1)
            calories_burned = st.number_input("Calories Burned", min_value=0, max_value=10000, step=50)
        
        with col2:
            calories_consumed = st.number_input("Calories Consumed", min_value=0, max_value=10000, step=50)
            workout_duration = st.number_input("Workout Duration (minutes)", min_value=0, max_value=240, step=5)
        
        workout_completed = st.checkbox("Workout Completed Today?")
        notes = st.text_area("Additional Notes", placeholder="How did you feel today?")
        
        if st.button("💾 Save Progress", use_container_width=True):
            log_progress(user_id, weight, calories_burned, workout_completed, workout_duration, notes)
            st.success("Progress logged successfully!")
            st.rerun()
    
    # Tab 2: Analytics & Charts
    with tabs[1]:
        st.subheader("📈 Progress Analytics")
        
        # Fetch progress data
        progress_data = get_user_progress(user_id, days=90)
        
        if progress_data and len(progress_data) > 0:
            df = pd.DataFrame(progress_data)
            df['date_recorded'] = pd.to_datetime(df['date_recorded'])
            
            # Sort by date
            df = df.sort_values('date_recorded')
            
            # Display metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                current_weight = df['weight'].iloc[-1]
                st.metric("Current Weight", f"{current_weight} kg")
            
            with col2:
                weight_change = df['weight'].iloc[-1] - df['weight'].iloc[0]
                st.metric("Total Weight Change", f"{weight_change:.1f} kg")
            
            with col3:
                avg_workout = df['workout_duration'].mean()
                st.metric("Avg Workout Duration", f"{avg_workout:.0f} min")
            
            with col4:
                workout_count = df['workout_completed'].sum()
                st.metric("Workouts Completed", f"{workout_count}")
            
            st.divider()
            
            # Weight trend chart
            st.subheader("📉 Weight Trend")
            fig_weight = px.line(df, x='date_recorded', y='weight',
                                title="Weight Progress Over Time",
                                labels={'date_recorded': 'Date', 'weight': 'Weight (kg)'},
                                markers=True)
            fig_weight.update_layout(hovermode='x unified')
            st.plotly_chart(fig_weight, use_container_width=True)
            
            # Calories vs Workout
            st.subheader("🔥 Calories & Workouts")
            
            col1, col2 = st.columns(2)
            
            with col1:
                fig_calories = px.bar(df, x='date_recorded', y=['calories_consumed', 'calories_burned'],
                                     title="Calories In vs Out",
                                     labels={'date_recorded': 'Date'})
                st.plotly_chart(fig_calories, use_container_width=True)
            
            with col2:
                fig_workout = px.bar(df, x='date_recorded', y='workout_duration',
                                    title="Daily Workout Duration",
                                    labels={'date_recorded': 'Date', 'workout_duration': 'Duration (min)'},
                                    color='workout_completed')
                st.plotly_chart(fig_workout, use_container_width=True)
        
        else:
            st.info("No progress data yet. Start logging your daily progress!")
    
    # Tab 3: Progress History
    with tabs[2]:
        st.subheader("📋 Progress History")
        
        progress_data = get_user_progress(user_id, days=365)
        
        if progress_data:
            df = pd.DataFrame(progress_data)
            df['date_recorded'] = pd.to_datetime(df['date_recorded']).dt.strftime('%Y-%m-%d')
            
            # Select columns to display
            display_df = df[['date_recorded', 'weight', 'calories_consumed', 'calories_burned', 'workout_duration', 'workout_completed', 'notes']]
            display_df.columns = ['Date', 'Weight (kg)', 'Calories In', 'Calories Out', 'Workout (min)', 'Completed', 'Notes']
            
            st.dataframe(display_df, use_container_width=True, hide_index=True)
            
            # Download option
            csv = display_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Progress as CSV",
                data=csv,
                file_name=f"fitness_progress_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
        else:
            st.info("No progress history yet!")


if __name__ == "__main__":
    show_progress_tracker()
