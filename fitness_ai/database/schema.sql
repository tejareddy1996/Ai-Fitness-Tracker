-- Create Database
CREATE DATABASE IF NOT EXISTS fitness_ai;
USE fitness_ai;

-- Table 1: Users
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    age INT,
    gender VARCHAR(20),
    height FLOAT,
    weight FLOAT,
    activity_level VARCHAR(50),
    fitness_goal VARCHAR(50),
    food_preference VARCHAR(100),
    budget INT,
    equipment TEXT,
    health_conditions TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Table 2: Workout Plans
CREATE TABLE IF NOT EXISTS workout_plans (
    workout_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    workout_day VARCHAR(20),
    exercise_name VARCHAR(100),
    sets INT,
    reps INT,
    duration INT,
    difficulty_level VARCHAR(20),
    calories_burned INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Table 3: Diet Plans
CREATE TABLE IF NOT EXISTS diet_plans (
    diet_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    meal_type VARCHAR(50),
    food_item VARCHAR(100),
    calories INT,
    protein FLOAT,
    carbs FLOAT,
    fats FLOAT,
    quantity VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Table 4: Progress Tracking
CREATE TABLE IF NOT EXISTS progress (
    progress_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    date_recorded DATE,
    weight FLOAT,
    calories_burned INT,
    calories_consumed INT,
    workout_completed BOOLEAN,
    workout_duration INT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Table 5: AI Recommendations
CREATE TABLE IF NOT EXISTS ai_recommendations (
    recommendation_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    recommendation_type VARCHAR(50),
    recommendation_text TEXT,
    generated_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Table 6: Food Database
CREATE TABLE IF NOT EXISTS foods (
    food_id INT AUTO_INCREMENT PRIMARY KEY,
    food_name VARCHAR(100),
    calories INT,
    protein FLOAT,
    carbs FLOAT,
    fats FLOAT,
    category VARCHAR(50),
    cuisine_type VARCHAR(50),
    price_per_portion INT
);

-- Insert Sample South Indian Food Data
INSERT INTO foods(food_name, calories, protein, carbs, fats, category, cuisine_type, price_per_portion) VALUES
('Idli', 58, 2.2, 12, 0.4, 'Breakfast', 'South Indian', 20),
('Dosa', 133, 3.8, 18, 5, 'Breakfast', 'South Indian', 30),
('Uttapam', 120, 4.5, 16, 4, 'Breakfast', 'South Indian', 30),
('Vada', 187, 3.5, 20, 10, 'Breakfast', 'South Indian', 25),
('Puttu', 95, 3.2, 18, 1.5, 'Breakfast', 'South Indian', 15),
('Appam', 110, 2.8, 20, 2, 'Breakfast', 'South Indian', 25),
('Brown Rice', 130, 2.7, 28, 0.3, 'Lunch', 'General', 50),
('Dal/Lentils', 116, 9, 20, 0.4, 'Lunch', 'General', 40),
('Sambar', 45, 1.5, 8, 1.2, 'Lunch', 'South Indian', 30),
('Rasam', 25, 1.2, 4, 0.8, 'Lunch', 'South Indian', 25),
('Chapati', 95, 3.2, 18, 1.2, 'Lunch', 'General', 20),
('Vegetables Curry', 80, 3.5, 12, 2.5, 'Lunch', 'General', 40),
('Boiled Eggs', 155, 13, 1.1, 11, 'Snack', 'General', 30),
('Peanuts', 567, 25.8, 16, 49, 'Snack', 'General', 40),
('Banana', 89, 1.1, 23, 0.3, 'Snack', 'General', 15),
('Yogurt', 100, 3.5, 12, 0.4, 'Snack', 'General', 30),
('Sprouts', 30, 3.2, 5, 0.2, 'Snack', 'General', 25),
('Upma', 150, 5, 25, 3, 'Breakfast', 'South Indian', 35);

-- Create Indexes for Performance
CREATE INDEX idx_user_email ON users(email);
CREATE INDEX idx_workout_user ON workout_plans(user_id);
CREATE INDEX idx_diet_user ON diet_plans(user_id);
CREATE INDEX idx_progress_user ON progress(user_id);
CREATE INDEX idx_progress_date ON progress(date_recorded);
