import streamlit as st
from ai.chatbot import get_fitness_response, get_motivation_message, answer_nutrition_question
from database.db import get_user_by_id

def show_chatbot():
    """AI Fitness Chatbot page"""
    
    if 'user_id' not in st.session_state:
        st.error("Please login to continue")
        return
    
    user_id = st.session_state['user_id']
    user = get_user_by_id(user_id)
    
    st.title("🤖 AI Fitness Assistant")
    st.write("Your personal fitness coach available 24/7!")
    
    st.divider()
    
    # Chat interface
    tabs = st.tabs(["General Questions", "Nutrition Help", "Motivation"])
    
    # Tab 1: General Fitness Questions
    with tabs[0]:
        st.subheader("💬 Ask Your Fitness Coach")
        
        col1, col2 = st.columns([4, 1])
        
        with col1:
            user_question = st.text_input("What's your fitness question?", 
                                         placeholder="e.g., How can I improve my running stamina?",
                                         key="fitness_question")
        
        with col2:
            ask_btn = st.button("Ask", use_container_width=True)
        
        if ask_btn and user_question:
            with st.spinner("Coach is thinking..."):
                user_profile = {
                    'age': user['age'],
                    'weight': user['weight'],
                    'fitness_goal': user['fitness_goal'],
                    'food_preference': user['food_preference']
                }
                
                response = get_fitness_response(user_question, user_profile)
                
                st.success("Coach's Response:")
                st.write(response)
    
    # Tab 2: Nutrition Questions
    with tabs[1]:
        st.subheader("🥗 Nutrition Questions")
        
        col1, col2 = st.columns([4, 1])
        
        with col1:
            nutrition_question = st.text_input("Ask about nutrition",
                                              placeholder="e.g., Is dosa healthy for weight loss?",
                                              key="nutrition_question")
        
        with col2:
            nutrition_btn = st.button("Ask", use_container_width=True, key="nutrition_btn")
        
        if nutrition_btn and nutrition_question:
            with st.spinner("Analyzing..."):
                response = answer_nutrition_question(nutrition_question, user['food_preference'])
                
                st.success("Nutrition Expert Response:")
                st.write(response)
    
    # Tab 3: Get Motivated
    with tabs[2]:
        st.subheader("💪 Get Motivated!")
        
        if st.button("Get Motivation Message", use_container_width=True):
            with st.spinner("Generating motivation..."):
                recent_progress = "Starting fresh!" if user['weight'] > 0 else "Making progress!"
                
                motivation = get_motivation_message(user['fitness_goal'], recent_progress)
                
                st.success("Your Daily Motivation:")
                st.write(f"### {motivation}")
    
    st.divider()
    
    # FAQ Section
    st.subheader("❓ Frequently Asked Questions")
    
    with st.expander("What exercises are best for weight loss?"):
        st.write("""
        **Best exercises for weight loss:**
        - **HIIT (High-Intensity Interval Training)**: Burns maximum calories in minimum time
        - **Running/Jogging**: Great cardio that burns 300-600 calories per 30 minutes
        - **Cycling**: Low impact but effective
        - **Weight Training**: Builds muscle which increases metabolic rate
        - **Swimming**: Full-body workout, easy on joints
        
        **Tip:** Combine cardio with strength training for best results!
        """)
    
    with st.expander("How much water should I drink daily?"):
        st.write("""
        **General Guidelines:**
        - **Rule of thumb**: 8-10 glasses (2-3 liters) per day
        - **Adjust based on**: Activity level, climate, body size
        - **Formula**: Drink half your body weight (in pounds) in ounces
        - **During exercise**: Extra 7-10 oz every 10-20 minutes
        
        **Signs of dehydration**: Dark urine, fatigue, dry mouth
        """)
    
    with st.expander("Can I eat carbs when trying to lose weight?"):
        st.write("""
        **Yes! Carbs are important:**
        - Choose **complex carbs**: Whole grains, brown rice, oats, legumes
        - Avoid **simple carbs**: White bread, sugar, processed foods
        - Timing matters: Eat carbs before/after workouts
        - **Portion control** is key: Don't eliminate, just moderate
        
        **Recommended**: 40-50% of daily calories from carbs
        """)
    
    with st.expander("How often should I exercise?"):
        st.write("""
        **Recommended frequency:**
        - **Beginners**: 3 days per week (allow recovery days)
        - **Intermediate**: 4-5 days per week
        - **Advanced**: 5-6 days per week with rest days
        
        **Structure:**
        - Mon-Wed-Fri: Strength training
        - Tue-Thu: Cardio or light workout
        - Sat: Optional active recovery
        - Sun: Complete rest
        """)


if __name__ == "__main__":
    show_chatbot()
