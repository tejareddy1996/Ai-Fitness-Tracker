# 🚀 QUICK START GUIDE

## 5-Minute Setup

### 1️⃣ Install Dependencies
```bash
cd C:\Users\TEJA REDDY\Desktop\fitness_ai
pip install -r requirements.txt
```

### 2️⃣ Setup MySQL Database
```bash
# Open MySQL command line
mysql -u root -p

# Then run:
mysql -u root -p < database/schema.sql
```

### 3️⃣ Configure Environment
Edit `.env` file:
```
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_DATABASE=fitness_ai
GEMINI_API_KEY=your_gemini_api_key
APP_SECRET_KEY=your_secret_key
DEBUG=True
```

**Get Gemini API Key:** https://makersuite.google.com/app/apikey

### 4️⃣ Run Application
```bash
streamlit run app.py
```

✅ App opens at: `http://localhost:8501`

---

## 📋 What's Included

### ✨ Features Ready to Use
- 👤 User Registration & Login
- 📊 BMI & Calorie Calculator
- 💪 AI Workout Generator (Gemini API)
- 🍽️ AI Diet Planner (Gemini API)
- 📈 Progress Tracker with Charts
- 🤖 AI Fitness Chatbot
- 📋 South Indian Food Database

### 📁 Project Files
```
✅ 8 Python page files (Streamlit)
✅ 3 AI modules (Workout, Diet, Chatbot)
✅ Database layer with ORM
✅ Authentication system
✅ Fitness calculators
✅ MySQL schema with sample data
```

---

## 🎯 How to Use

### First Time User Flow
1. **Register** → Create account with body measurements
2. **Profile** → Set fitness goals, preferences, budget
3. **Workout Planner** → Generate AI-powered 7-day plan
4. **Diet Planner** → Get personalized meals within budget
5. **Progress** → Log daily weight and workouts
6. **Chatbot** → Ask fitness questions anytime

### Example Workflow
```
New User → Register (Age 25, 75kg, Weight Loss Goal)
         → Update Profile (Vegetarian, ₹150/day budget)
         → Generate Workout (7-day plan created)
         → Generate Diet (Personalized meals)
         → Log Progress (Track daily)
         → Chat with AI (Get motivation)
```

---

## 🔧 Troubleshooting

### ❌ MySQL Connection Error
```bash
# Check MySQL is running
mysql -u root -p -e "SELECT 1;"

# Verify .env settings
```

### ❌ Gemini API Not Working
- Verify API key in `.env`
- Check internet connection
- Ensure API has usage quota

### ❌ Streamlit won't start
```bash
pip install --upgrade streamlit
streamlit run app.py
```

---

## 📚 File Structure
```
fitness_ai/
├── app.py (Main Streamlit app)
├── requirements.txt (Dependencies)
├── .env (Configuration)
├── README.md (Full documentation)
├── QUICKSTART.md (This file)
│
├── pages/ (7 UI pages)
├── database/ (MySQL operations)
├── ai/ (3 AI modules)
├── utils/ (Auth & Calculators)
└── assets/ (Images/data)
```

---

## 💡 Pro Tips

1. **Test with dummy data first** - Don't wait for perfect setup
2. **Start simple** - Use basic workouts before complex plans
3. **Use free tier** - Gemini API has free daily quota
4. **Track consistently** - Better recommendations with data
5. **Customize meals** - Add local foods to database

---

## 🚀 Next Steps

1. ✅ Complete setup (follow above)
2. ✅ Test registration
3. ✅ Generate sample workout plan
4. ✅ Try diet planner
5. ✅ Use AI chatbot
6. ✅ Customize for your needs

---

**Ready to transform your fitness journey? Let's go! 💪**

For detailed docs, see: `README.md`
