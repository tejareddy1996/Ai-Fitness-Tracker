import os
import sqlite3
from datetime import date, timedelta
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

SQLITE_DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'fitness_ai.db'))

SQLITE_SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    age INTEGER,
    gender TEXT,
    height REAL,
    weight REAL,
    activity_level TEXT,
    fitness_goal TEXT,
    food_preference TEXT,
    budget INTEGER,
    equipment TEXT,
    health_conditions TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS workout_plans (
    workout_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    workout_day TEXT,
    exercise_name TEXT,
    sets INTEGER,
    reps INTEGER,
    duration INTEGER,
    difficulty_level TEXT,
    calories_burned INTEGER,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS diet_plans (
    diet_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    meal_type TEXT,
    food_item TEXT,
    calories INTEGER,
    protein REAL,
    carbs REAL,
    fats REAL,
    quantity TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS progress (
    progress_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    date_recorded TEXT,
    weight REAL,
    calories_burned INTEGER,
    calories_consumed INTEGER,
    workout_completed INTEGER,
    workout_duration INTEGER,
    notes TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS ai_recommendations (
    recommendation_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    recommendation_type TEXT,
    recommendation_text TEXT,
    generated_date TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS foods (
    food_id INTEGER PRIMARY KEY AUTOINCREMENT,
    food_name TEXT,
    calories INTEGER,
    protein REAL,
    carbs REAL,
    fats REAL,
    category TEXT,
    cuisine_type TEXT,
    price_per_portion INTEGER
);
"""

class DatabaseConnection:
    """Handle database connection with MySQL first, SQLite fallback."""

    def __init__(self):
        self.host = os.getenv('MYSQL_HOST', 'localhost')
        self.user = os.getenv('MYSQL_USER', 'root')
        self.password = os.getenv('MYSQL_PASSWORD', '')
        self.database = os.getenv('MYSQL_DATABASE', 'fitness_ai')
        self.connection = None
        self.backend = None
        self.last_error = None

    def connect(self):
        """Establish database connection."""
        try:
            import mysql.connector
            from mysql.connector import Error

            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            self.backend = 'mysql'
            self.last_error = None
            return self.connection
        except Exception as e:
            self.last_error = e
            st.warning("MySQL unreachable, falling back to local SQLite database.")

        try:
            self.connection = sqlite3.connect(SQLITE_DB_PATH, check_same_thread=False)
            self.connection.row_factory = sqlite3.Row
            self.backend = 'sqlite'
            self.last_error = None
            self._initialize_sqlite()
            return self.connection
        except Exception as e:
            self.last_error = e
            st.error(f"Local database error: {e}")
            return None

    def _initialize_sqlite(self):
        """Create SQLite tables if they do not exist."""
        cursor = self.connection.cursor()
        cursor.execute("PRAGMA foreign_keys = ON")
        for statement in SQLITE_SCHEMA.split(';'):
            sql = statement.strip()
            if sql:
                cursor.execute(sql)
        self.connection.commit()

    def _adapt_query(self, query):
        if self.backend == 'sqlite':
            return query.replace('%s', '?')
        return query

    def disconnect(self):
        """Close database connection."""
        if self.connection:
            try:
                self.connection.close()
            except Exception:
                pass

    def execute_query(self, query, params=None):
        """Execute INSERT, UPDATE, DELETE queries."""
        if not self.connection:
            st.error("Database connection not established.")
            return None

        cursor = self.connection.cursor()
        try:
            sql = self._adapt_query(query)
            cursor.execute(sql, params or ())
            self.connection.commit()
            return cursor.lastrowid
        except Exception as e:
            st.error(f"Query Execution Error: {e}")
            return None
        finally:
            cursor.close()

    def fetch_all(self, query, params=None):
        """Fetch all results."""
        if not self.connection:
            st.error("Database connection not established.")
            return None

        cursor = self.connection.cursor()
        try:
            sql = self._adapt_query(query)
            cursor.execute(sql, params or ())
            rows = cursor.fetchall()
            if self.backend == 'sqlite':
                return [dict(row) for row in rows]
            return rows
        except Exception as e:
            st.error(f"Fetch Error: {e}")
            return None
        finally:
            cursor.close()

    def fetch_one(self, query, params=None):
        """Fetch single result."""
        if not self.connection:
            st.error("Database connection not established.")
            return None

        cursor = self.connection.cursor()
        try:
            sql = self._adapt_query(query)
            cursor.execute(sql, params or ())
            row = cursor.fetchone()
            if self.backend == 'sqlite' and row is not None:
                return dict(row)
            return row
        except Exception as e:
            st.error(f"Fetch Error: {e}")
            return None
        finally:
            cursor.close()


def get_db():
    """Get database connection."""
    db = DatabaseConnection()
    if db.connect():
        return db
    return None


# User Management Functions
def register_user(name, email, password_hash, age, gender, height, weight):
    """Register new user"""
    db = get_db()
    if not db:
        return None
    query = """
    INSERT INTO users (name, email, password, age, gender, height, weight, activity_level, fitness_goal)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    params = (name, email, password_hash, age, gender, height, weight, "Moderate", "General Fitness")
    result = db.execute_query(query, params)
    db.disconnect()
    return result


def get_user_by_email(email):
    """Get user by email"""
    db = get_db()
    if not db:
        return None
    query = "SELECT * FROM users WHERE email = %s"
    result = db.fetch_one(query, (email,))
    db.disconnect()
    return result


def get_user_by_id(user_id):
    """Get user by ID"""
    db = get_db()
    if not db:
        return None
    query = "SELECT * FROM users WHERE user_id = %s"
    result = db.fetch_one(query, (user_id,))
    db.disconnect()
    return result


def update_user_profile(user_id, **kwargs):
    """Update user profile"""
    db = get_db()
    if not db:
        return None
    fields = []
    values = []
    
    for key, value in kwargs.items():
        fields.append(f"{key} = %s")
        values.append(value)
    
    values.append(user_id)
    query = f"UPDATE users SET {', '.join(fields)} WHERE user_id = %s"
    db.execute_query(query, values)
    db.disconnect()


# Workout Management
def save_workout_plan(user_id, workouts):
    """Save workout plan"""
    db = get_db()
    if not db:
        return None
    for workout in workouts:
        query = """
        INSERT INTO workout_plans (user_id, workout_day, exercise_name, sets, reps, duration, difficulty_level, calories_burned)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            user_id,
            workout.get('day'),
            workout.get('exercise'),
            workout.get('sets'),
            workout.get('reps'),
            workout.get('duration'),
            workout.get('difficulty', 'Moderate'),
            workout.get('calories_burned', 0)
        )
        db.execute_query(query, params)
    db.disconnect()


def get_user_workout_plan(user_id):
    """Get user workout plan"""
    db = get_db()
    if not db:
        return None
    query = "SELECT * FROM workout_plans WHERE user_id = %s ORDER BY workout_day"
    results = db.fetch_all(query, (user_id,))
    db.disconnect()
    return results


# Diet Management
def save_diet_plan(user_id, meals):
    """Save diet plan"""
    db = get_db()
    if not db:
        return None
    for meal in meals:
        query = """
        INSERT INTO diet_plans (user_id, meal_type, food_item, calories, protein, carbs, fats, quantity)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            user_id,
            meal.get('meal_type'),
            meal.get('food'),
            meal.get('calories'),
            meal.get('protein'),
            meal.get('carbs'),
            meal.get('fats'),
            meal.get('quantity', '1 serving')
        )
        db.execute_query(query, params)
    db.disconnect()


def get_user_diet_plan(user_id):
    """Get user diet plan"""
    db = get_db()
    if not db:
        return None
    query = "SELECT * FROM diet_plans WHERE user_id = %s"
    results = db.fetch_all(query, (user_id,))
    db.disconnect()
    return results


# Progress Tracking
def log_progress(user_id, weight, calories_burned, workout_completed, workout_duration, notes=""):
    """Log daily progress"""
    db = get_db()
    if not db:
        return None

    if db.backend == 'sqlite':
        query = """
        INSERT INTO progress (user_id, date_recorded, weight, calories_burned, workout_completed, workout_duration, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        params = (user_id, date.today().isoformat(), weight, calories_burned, int(workout_completed), workout_duration, notes)
    else:
        query = """
        INSERT INTO progress (user_id, date_recorded, weight, calories_burned, workout_completed, workout_duration, notes)
        VALUES (%s, CURDATE(), %s, %s, %s, %s, %s)
        """
        params = (user_id, weight, calories_burned, workout_completed, workout_duration, notes)

    result = db.execute_query(query, params)
    db.disconnect()
    return result


def get_user_progress(user_id, days=30):
    """Get user progress"""
    db = get_db()
    if not db:
        return None

    if db.backend == 'sqlite':
        query = """
        SELECT * FROM progress
        WHERE user_id = ? AND date(date_recorded) >= date('now', ?)
        ORDER BY date_recorded
        """
        params = (user_id, f'-{days} days')
    else:
        query = f"""
        SELECT * FROM progress 
        WHERE user_id = %s AND date_recorded >= DATE_SUB(CURDATE(), INTERVAL {days} DAY)
        ORDER BY date_recorded
        """
        params = (user_id,)

    results = db.fetch_all(query, params)
    db.disconnect()
    return results
