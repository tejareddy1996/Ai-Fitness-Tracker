"""AI Workout Generator using Gemini API"""
import google.generativeai as genai
import os
from dotenv import load_dotenv
import streamlit as st
import json

load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))


def generate_workout_plan(user_profile):
    """
    Generate personalized workout plan using Gemini AI
    
    user_profile: {
        'age': int,
        'weight': float,
        'height': float,
        'fitness_goal': str,
        'activity_level': str,
        'equipment': str,
        'health_conditions': str
    }
    """
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        prompt = f"""
Create a detailed 7-day personalized workout plan with the following specifications:

User Profile:
- Age: {user_profile.get('age', 25)} years
- Weight: {user_profile.get('weight', 70)} kg
- Height: {user_profile.get('height', 1.75)} m
- Fitness Goal: {user_profile.get('fitness_goal', 'General Fitness')}
- Activity Level: {user_profile.get('activity_level', 'Moderate')}
- Equipment Available: {user_profile.get('equipment', 'Bodyweight only')}
- Health Conditions: {user_profile.get('health_conditions', 'None')}

Please provide a structured workout plan in the following JSON format:
{{
    "workout_plan": [
        {{
            "day": "Monday",
            "focus": "Upper Body",
            "exercises": [
                {{
                    "name": "Exercise Name",
                    "sets": 3,
                    "reps": 12,
                    "duration": 45,
                    "rest": 60,
                    "difficulty": "Moderate",
                    "calories_burned": 150,
                    "instructions": "Step by step instructions"
                }}
            ]
        }}
    ],
    "weekly_summary": {{
        "total_exercises": 35,
        "total_duration": 300,
        "focus_areas": ["Cardio", "Strength", "Flexibility"],
        "rest_days": 2
    }},
    "tips": ["Tip 1", "Tip 2", "Tip 3"]
}}

Make sure the exercises are appropriate for the fitness level and equipment available.
"""
        
        response = model.generate_content(prompt)
        response_text = response.text
        
        # Try to extract JSON from the response
        try:
            # Find JSON in response
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                json_str = response_text[json_start:json_end]
                workout_data = json.loads(json_str)
                return workout_data
        except:
            pass
        
        return {"raw_response": response_text}
    
    except Exception as e:
        st.error(f"Error generating workout plan: {str(e)}")
        return None


def generate_workout_modification(user_profile, reason):
    """Generate modified workout plan based on feedback"""
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        prompt = f"""
The user with the following profile:
- Age: {user_profile.get('age')}
- Weight: {user_profile.get('weight')} kg
- Goal: {user_profile.get('fitness_goal')}

Wants to modify their workout plan for the following reason: {reason}

Please suggest modifications to their routine that address this concern.
"""
        
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        st.error(f"Error modifying workout: {str(e)}")
        return None


def get_exercise_details(exercise_name):
    """Get detailed information about an exercise"""
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        prompt = f"""
Provide detailed information about the exercise: {exercise_name}

Include:
1. Proper form and technique
2. Common mistakes to avoid
3. Variations
4. Benefits
5. Precautions

Keep response concise and practical.
"""
        
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        st.error(f"Error fetching exercise details: {str(e)}")
        return None
