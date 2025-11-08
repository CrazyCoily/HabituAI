from fastapi import FastAPI
from pydantic import BaseModel
from database import load_data, save_data
from ai_analysis import analyze_habit

app = FastAPI()

# define habit model
class HabitEntry(BaseModel):
    name: str
    description: str
    date: str

# endpoint to log habit# -------------------------------
# 1️⃣ Import required modules
# -------------------------------
from fastapi import FastAPI
from pydantic import BaseModel
from database import load_data, save_data
from ai_analysis import analyze_habit

# -------------------------------
# 2️⃣ Create FastAPI instance
# -------------------------------
app = FastAPI()

# -------------------------------
# 3️⃣ Define the structure of a habit log
# -------------------------------
# Pydantic model is like a contract — it ensures data received from frontend is valid.
class HabitEntry(BaseModel):
    name: str           # e.g. "Workout"
    description: str    # e.g. "Did 30 pushups today"
    date: str           # e.g. "2025-11-07"

# -------------------------------
# 4️⃣ POST endpoint — add a habit log
# -------------------------------
@app.post("/log")
def log_habit(entry: HabitEntry):
    """
    Receives a habit entry, analyzes it with AI,
    saves it to database, and returns feedback.
    """

    # Step 1: Load existing data
    data = load_data()  # returns list of dicts

    # Step 2: Convert entry (Pydantic object) to dictionary
    habit_dict = entry.dict()

    # Step 3: Analyze with local AI (Ollama)
    ai_feedback = analyze_habit(habit_dict)

    # Step 4: Add AI feedback to the entry
    habit_dict["ai_feedback"] = ai_feedback

    # Step 5: Save it to the list
    data.append(habit_dict)
    save_data(data)

    # Step 6: Return a response
    return {
        "message": "Habit logged successfully!",
        "ai_feedback": ai_feedback
    }

# -------------------------------
# 5️⃣ GET endpoint — get all habits
# -------------------------------
@app.get("/habits")
def get_habits():
    """
    Returns the list of all logged habits.
    """
    data = load_data()
    return {"habits": data}

@app.post("/log")
def log_habit(entry: HabitEntry):
    # load current habits
    # append new habit entry
    # run AI analysis (call analyze_habit)
    # save updated list
    # return success + AI feedback
    pass

# endpoint to fetch all habits
@app.get("/habits")
def get_habits():
    # load and return data from database
    pass
