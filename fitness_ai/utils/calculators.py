"""Fitness Calculators - BMI, BMR, Calories, etc."""

def calculate_bmi(weight, height):
    """
    Calculate BMI (Body Mass Index)
    weight: in kg
    height: in meters
    """
    if height == 0:
        return None
    bmi = weight / (height ** 2)
    return round(bmi, 2)


def get_bmi_category(bmi):
    """Get BMI category"""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal Weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def calculate_bmr(weight, height, age, gender):
    """
    Calculate BMR (Basal Metabolic Rate)
    weight: in kg
    height: in cm
    age: in years
    gender: 'Male' or 'Female'
    """
    height_cm = height * 100  # Convert meters to cm
    
    if gender.lower() == "male":
        bmr = 10 * weight + 6.25 * height_cm - 5 * age + 5
    else:  # Female
        bmr = 10 * weight + 6.25 * height_cm - 5 * age - 161
    
    return round(bmr, 2)


def calculate_daily_calories(bmr, activity_level):
    """
    Calculate Daily Calorie Requirement
    activity_level: 'Sedentary', 'Moderate', 'Active', 'Very Active'
    """
    activity_factors = {
        "Sedentary": 1.2,
        "Moderate": 1.55,
        "Active": 1.75,
        "Very Active": 1.9
    }
    
    factor = activity_factors.get(activity_level, 1.55)
    daily_calories = bmr * factor
    return round(daily_calories, 2)


def calculate_calorie_deficit(daily_calories, goal):
    """Calculate calorie deficit based on fitness goal"""
    goals = {
        "Lose Weight": 0.85,  # 15% deficit
        "Maintain Weight": 1.0,
        "Gain Muscle": 1.1   # 10% surplus
    }
    
    factor = goals.get(goal, 1.0)
    adjusted_calories = daily_calories * factor
    return round(adjusted_calories, 2)


def calculate_macros(daily_calories, diet_type="balanced"):
    """
    Calculate macronutrient distribution
    diet_type: 'balanced', 'high_protein', 'low_carb'
    """
    macros = {}
    
    if diet_type == "balanced":
        # 50% Carbs, 25% Protein, 25% Fats
        macros['carbs'] = daily_calories * 0.5 / 4
        macros['protein'] = daily_calories * 0.25 / 4
        macros['fats'] = daily_calories * 0.25 / 9
    
    elif diet_type == "high_protein":
        # 40% Carbs, 35% Protein, 25% Fats
        macros['carbs'] = daily_calories * 0.4 / 4
        macros['protein'] = daily_calories * 0.35 / 4
        macros['fats'] = daily_calories * 0.25 / 9
    
    elif diet_type == "low_carb":
        # 25% Carbs, 30% Protein, 45% Fats
        macros['carbs'] = daily_calories * 0.25 / 4
        macros['protein'] = daily_calories * 0.30 / 4
        macros['fats'] = daily_calories * 0.45 / 9
    
    return {k: round(v, 2) for k, v in macros.items()}


def calculate_calories_burned(weight, exercise_type, duration):
    """
    Estimate calories burned during exercise
    weight: in kg
    exercise_type: type of exercise
    duration: in minutes
    MET (Metabolic Equivalent) values for different activities
    """
    met_values = {
        "Walking (3 mph)": 3.5,
        "Walking (4 mph)": 5.0,
        "Running (5 mph)": 8.3,
        "Running (6 mph)": 9.8,
        "Cycling (12 mph)": 8.0,
        "Swimming": 8.0,
        "Weight Training": 6.0,
        "Yoga": 2.5,
        "HIIT": 10.0,
        "Jumping Jacks": 8.0,
        "Pushups": 7.0,
        "Squats": 5.5
    }
    
    met = met_values.get(exercise_type, 5.0)
    calories_burned = (met * weight * duration) / 60
    
    return round(calories_burned, 2)


def estimate_weight_change(current_weight, weekly_deficit_surplus):
    """
    Estimate weight change over time
    weekly_deficit_surplus: calories per week
    1 kg ≈ 7700 calories
    """
    weight_change_per_week = weekly_deficit_surplus / 7700
    weight_change_per_month = weight_change_per_week * 4.33
    weight_change_per_year = weight_change_per_week * 52
    
    return {
        "weekly": round(weight_change_per_week, 2),
        "monthly": round(weight_change_per_month, 2),
        "yearly": round(weight_change_per_year, 2),
        "projected_3months": round(current_weight + (weight_change_per_week * 13), 2),
        "projected_6months": round(current_weight + (weight_change_per_week * 26), 2)
    }
