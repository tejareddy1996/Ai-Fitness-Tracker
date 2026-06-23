# Fitness AI Planner - Project Setup Guide

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.8+
- MySQL Server installed and running
- API Key from Gemini API (get free at https://makersuite.google.com/app/apikey)

### 2. Environment Setup

**Step 1: Install Dependencies**
```bash
pip install -r requirements.txt
```

**Step 2: Configure MySQL**
```sql
-- Run the database schema
mysql -u root -p < database/schema.sql
```

**Step 3: Create .env File**
Edit `.env` and add your configuration:
```
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=fitness_ai
GEMINI_API_KEY=your_gemini_api_key_here
APP_SECRET_KEY=your_secret_key
DEBUG=True
```

### 3. Run the Application

```bash
streamlit run app.py
```

The app will open at: `http://localhost:8501`

---

## 📁 Project Structure

```
fitness_ai/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── .env                      # Environment configuration
│
├── pages/                    # Streamlit pages
│   ├── home.py              # Dashboard & welcome
│   ├── auth.py              # Login & registration
│   ├── profile.py           # User profile management
│   ├── workout.py           # Workout planner
│   ├── diet.py              # Diet planner
│   ├── progress.py          # Progress tracking
│   └── chatbot.py           # AI fitness assistant
│
├── database/                # Database layer
│   ├── db.py                # Database operations
│   └── schema.sql           # Database schema
│
├── ai/                      # AI modules
│   ├── workout_generator.py # AI workout generation
│   ├── diet_generator.py    # AI diet generation
│   └── chatbot.py           # AI fitness chatbot
│
├── utils/                   # Utility functions
│   ├── auth.py              # Authentication
│   └── calculators.py       # Fitness calculations
│
└── assets/                  # Images, data files
```

---

## ⚙️ Configuration Details

### MySQL Setup
1. Create database: `fitness_ai`
2. Run `database/schema.sql` to create tables
3. Database includes:
   - Users (profiles)
   - Workout Plans
   - Diet Plans
   - Progress Tracking
   - AI Recommendations
   - Food Database

### Gemini API Setup
1. Get API Key: https://makersuite.google.com/app/apikey
2. Add to `.env` file
3. Used for:
   - Generating personalized workout plans
   - Creating diet recommendations
   - AI fitness chatbot responses
   - Nutrition analysis

---

## 🎯 Features

### 1. User Management
- ✅ User Registration
- ✅ Profile Management
- ✅ Authentication with password hashing

### 2. Fitness Calculations
- ✅ BMI Calculator
- ✅ BMR (Basal Metabolic Rate)
- ✅ Daily Calorie Requirements
- ✅ Macronutrient Distribution
- ✅ Calories Burned Estimation

### 3. AI Workout Generator
- ✅ Personalized 7-day plans
- ✅ Based on age, weight, fitness goal, equipment
- ✅ Exercise details and form guidance
- ✅ Plan saving and modifications

### 4. AI Diet Planner
- ✅ Personalized 7-day meal plans
- ✅ Budget-aware recommendations
- ✅ Cultural food preferences
- ✅ Meal prep guides
- ✅ Food alternatives

### 5. Progress Tracking
- ✅ Daily progress logging
- ✅ Weight trend charts
- ✅ Calorie tracking
- ✅ Workout statistics
- ✅ CSV export

### 6. AI Fitness Chatbot
- ✅ General fitness questions
- ✅ Nutrition advice
- ✅ Motivation messages
- ✅ Personalized responses
- ✅ FAQ section

---

## 🔧 Customization

### Add New Exercises
Edit `ai/workout_generator.py` to customize exercise generation prompts

### Modify Diet Plans
Update `ai/diet_generator.py` to adjust meal recommendation logic

### Add New Food Items
Insert into `foods` table in MySQL:
```sql
INSERT INTO foods(food_name, calories, protein, carbs, fats, category, cuisine_type, price_per_portion)
VALUES('Food Name', 100, 5, 15, 3, 'Breakfast', 'South Indian', 50);
```

---

## 📊 Database Tables

### Users
- user_id, name, email, password, age, gender, height, weight
- activity_level, fitness_goal, food_preference, budget
- equipment, health_conditions

### Workout Plans
- workout_id, user_id, workout_day, exercise_name
- sets, reps, duration, difficulty_level, calories_burned

### Diet Plans
- diet_id, user_id, meal_type, food_item
- calories, protein, carbs, fats, quantity

### Progress
- progress_id, user_id, date_recorded, weight
- calories_burned, calories_consumed, workout_completed

---

## 🐛 Troubleshooting

### MySQL Connection Error
```bash
# Check MySQL is running
mysql -u root -p -e "SELECT 1"

# Update .env with correct credentials
```

### Gemini API Error
```bash
# Verify API key is correct
# Check internet connection
# API rate limits: Free tier has usage limits
```

### Streamlit Not Found
```bash
pip install streamlit==1.28.1
```

---

## 📈 Advanced Features (Future)

- [ ] Image food recognition
- [ ] Voice assistant
- [ ] Weekly email reports
- [ ] Body transformation prediction
- [ ] Social features (share progress)
- [ ] Wearable device integration

---

## 📝 License

This is a student project. Feel free to modify and use for learning purposes.

---

## 📧 Support

For issues or questions:
1. Check the troubleshooting section
2. Review database schema
3. Verify API configuration
4. Check `.env` file setup

Happy Fitness Journey! 🏋️💪
