from contextlib import asynccontextmanager
from fastapi import FastAPI, Body
from pydantic import BaseModel
from ai_analysis import analyze_habit
from fastapi import HTTPException
from sqlite_db import (
    init_db,
    insert_habit,
    get_all_habits,
    delete_habit_by_name,
    reset_habits,
    update_habit
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    init_db()
    yield
    # shutdown if needed in the future

app = FastAPI(lifespan=lifespan)

# habit model
class HabitEntry(BaseModel):
    name: str
    description: str
    date: str

# 
@app.post("/log")
def log_habit(entry: HabitEntry):
    ai_feedback = analyze_habit(entry.model_dump())
    insert_habit(entry.name, entry.description, entry.date, ai_feedback)

    return {
        "message": "Habit logged successfully!",
        "ai_feedback": ai_feedback
    }


# 
@app.get("/habits")
def get_habits():
    return {"habits": get_all_habits()}


# 
@app.put("/update/{old_name}")
def update_habit_route(old_name: str, updated: HabitEntry):
    success = update_habit(
        old_name,
        updated.name,
        updated.description,
        updated.date
    )

    if not success:
        raise HTTPException(status_code=404, detail="Habit not found")

    return {"message": "Habit updated successfully."}


# 
@app.delete("/delete/{habit_name}")
def delete_habit_route(habit_name: str):
    success = delete_habit_by_name(habit_name)

    if not success:
        raise HTTPException(status_code=404, detail="Habit not found")

    return {"message": "Habit deleted successfully."}


# 
@app.post("/reset")
def reset_habits_route():
    reset_habits()
    return {"message": "All habits deleted."}