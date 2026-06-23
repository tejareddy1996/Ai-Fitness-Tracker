"""AI Fitness Chatbot using Gemini API"""
import google.generativeai as genai
import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))


def get_fitness_response(user_query, user_profile=None):
    """
    Get AI fitness coach response to user query
    
    user_profile: {
        'age': int,
        'weight': float,
        'fitness_goal': str,
        'food_preference': str
    }
    """
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        # Build context with user profile
        profile_context = ""
        if user_profile:
            profile_context = f"""
User Profile (for context):
- Age: {user_profile.get('age', 'Not specified')} years
- Weight: {user_profile.get('weight', 'Not specified')} kg
- Fitness Goal: {user_profile.get('fitness_goal', 'Not specified')}
- Food Preference: {user_profile.get('food_preference', 'Not specified')}

"""
        
        prompt = f"""
You are a certified fitness coach and nutritionist with expertise in:
- Personalized workout programming
- Nutritional guidance
- Health and wellness coaching
- Injury prevention

{profile_context}

User Question: {user_query}

Provide practical, evidence-based advice. Keep the response concise but comprehensive.
If the question is outside fitness/nutrition, politely redirect to fitness topics.
"""
        
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        return f"Error getting response: {str(e)}"


def get_daily_fitness_tip():
    """Get a daily fitness tip"""
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        prompt = """
Generate a single, practical fitness tip for today that is:
1. Evidence-based
2. Easy to implement
3. Motivational
4. Relevant to overall wellness

Keep it to 2-3 sentences maximum.
"""
        
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        return f"Error generating tip: {str(e)}"


def get_motivation_message(fitness_goal, progress):
    """Get motivational message based on goal and progress"""
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        prompt = f"""
Generate a motivational fitness message for someone with the following:
- Goal: {fitness_goal}
- Recent Progress: {progress}

Make it personal, encouraging, and action-oriented (2-3 sentences).
"""
        
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        return f"Error generating message: {str(e)}"


def get_injury_prevention_advice(exercise_name):
    """Get injury prevention advice for an exercise"""
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        prompt = f"""
Provide injury prevention advice specifically for: {exercise_name}

Include:
1. Common injuries related to this exercise
2. Proper form cues
3. Warm-up recommendations
4. When to seek medical attention
5. Modifications for pain/discomfort

Keep it practical and specific.
"""
        
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        return f"Error generating advice: {str(e)}"


def answer_nutrition_question(question, dietary_preference=""):
    """Answer nutrition-related questions"""
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        preference_context = f"Consider dietary preference: {dietary_preference}" if dietary_preference else ""
        
        prompt = f"""
As a nutrition expert, answer this question:
{question}

{preference_context}

Provide evidence-based, practical advice. Include specific food examples if relevant.
"""
        
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        return f"Error answering question: {str(e)}"
