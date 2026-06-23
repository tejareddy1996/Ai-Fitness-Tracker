"""AI Diet Generator using Gemini API"""
import google.generativeai as genai
import os
from dotenv import load_dotenv
import streamlit as st
import json

load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))


def generate_diet_plan(user_profile):
    """
    Generate personalized diet plan using Gemini AI
    
    user_profile: {
        'age': int,
        'weight': float,
        'height': float,
        'fitness_goal': str,
        'food_preference': str,
        'budget': int,
        'daily_calories': float
    }
    """
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        prompt = f"""
Create a detailed 7-day personalized diet plan with the following specifications:

User Profile:
- Age: {user_profile.get('age', 25)} years
- Weight: {user_profile.get('weight', 70)} kg
- Height: {user_profile.get('height', 1.75)} m
- Fitness Goal: {user_profile.get('fitness_goal', 'General Fitness')}
- Food Preference: {user_profile.get('food_preference', 'Vegetarian')}
- Daily Budget: ₹{user_profile.get('budget', 200)}
- Target Daily Calories: {user_profile.get('daily_calories', 2000)} kcal

Please provide a structured diet plan in the following JSON format:
{{
    "diet_plan": [
        {{
            "day": "Monday",
            "meals": [
                {{
                    "meal_type": "Breakfast",
                    "time": "7:00 AM",
                    "foods": [
                        {{
                            "name": "Food Name",
                            "quantity": "1 cup",
                            "calories": 100,
                            "protein": 5,
                            "carbs": 20,
                            "fats": 2
                        }}
                    ],
                    "total_calories": 300,
                    "cost": 30
                }}
            ],
            "total_daily_calories": 2000
        }}
    ],
    "macros_target": {{
        "protein": 150,
        "carbs": 200,
        "fats": 67
    }},
    "tips": ["Tip 1", "Tip 2", "Tip 3"]
}}

Ensure meals are culturally appropriate, within budget, and align with the fitness goal.
"""
        
        response = model.generate_content(prompt)
        response_text = response.text
        
        # Try to extract JSON from the response
        try:
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                json_str = response_text[json_start:json_end]
                diet_data = json.loads(json_str)
                return diet_data
        except:
            pass
        
        return {"raw_response": response_text}
    
    except Exception as e:
        st.error(f"Error generating diet plan: {str(e)}")
        return None


def get_food_alternatives(food_name, restrictions=""):
    """Get alternative foods for dietary restrictions"""
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        prompt = f"""
For the food item: {food_name}
Restrictions: {restrictions}

Suggest 5 healthy alternatives with similar nutritional value. 
Include calorie content and brief explanation for each alternative.
"""
        
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        st.error(f"Error fetching alternatives: {str(e)}")
        return None


def analyze_daily_nutrition(meals, daily_calories):
    """Analyze nutritional content of daily meals"""
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        meals_text = "\n".join([f"- {meal}" for meal in meals])
        
        prompt = f"""
Analyze the nutritional content of these meals for the day:
{meals_text}

Target Daily Calories: {daily_calories}

Provide:
1. Total calories (estimate)
2. Macro breakdown (protein, carbs, fats)
3. Nutritional balance assessment
4. Suggestions for improvement
5. Any nutritional deficiencies
"""
        
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        st.error(f"Error analyzing nutrition: {str(e)}")
        return None


def get_meal_prep_guide(meal_name):
    """Get meal preparation guide"""
    try:
        model = genai.GenerativeModel("gemini-pro")
        
        prompt = f"""
Provide a detailed meal preparation guide for: {meal_name}

Include:
1. Ingredients needed
2. Step-by-step instructions
3. Prep time and cooking time
4. Storage tips
5. Nutritional information
6. Budget estimation
"""
        
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        st.error(f"Error generating guide: {str(e)}")
        return None
