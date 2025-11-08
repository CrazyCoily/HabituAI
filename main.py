from fastapi import FastAPI
from pydantic import BaseModel
from database import load_data, save_data
from ai_analysis import analyze_habit

app = FastAPI()

# habit model
class HabitEntry(BaseModel):
    name: str
    description: str
    date: str
      

# habit log
@app.post("/log")
def log_habit(entry: HabitEntry):
    """
    Receives a habit entry, analyzes it with AI,
    saves it to database, and returns feedback.
    """


    data = load_data()  # returns list of dicts

    # Convert entry to dictionary
    habit_dict = entry.dict()

    # ai_analysis.py
    ai_feedback = analyze_habit(habit_dict)

    # + ai_feedback
    habit_dict["ai_feedback"] = ai_feedback

    # save data
    data.append(habit_dict)
    save_data(data)

    # response
    return {
        "message": "Habit logged successfully!",
        "ai_feedback": ai_feedback
    }

# get all saved habits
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
