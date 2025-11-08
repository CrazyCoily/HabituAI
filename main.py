from fastapi import FastAPI, Body
from pydantic import BaseModel
from database import load_data, save_data, update_habit
from ai_analysis import analyze_habit
from fastapi import HTTPException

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


# DELETE endpoint to remove a habit by name
@app.delete("/delete/{habit_name}")
def delete_habit(habit_name: str):
    """
    Deletes a habit by its name.
    """
    data = load_data()
    updated_data = [habit for habit in data if habit["name"].lower() != habit_name.lower()]

    if len(updated_data) == len(data):
        raise HTTPException(status_code=404, detail=f"Habit '{habit_name}' not found")

    save_data(updated_data)
    return {"message": f"Habit '{habit_name}' deleted successfully."}


# POST endpoint to reset (delete all habits)
@app.post("/reset")
def reset_habits():
    """
    Deletes all habits (resets the database).
    """
    save_data([])  # overwrite w empty list
    return {"message": "All habits have been cleared."}

@app.put("/update/{old_name}")
def update_habit_route(
    old_name: str,
    new_name: str = Body(None),
    new_description: str = Body(None),
    new_date: str = Body(None)
):
    """
    Updates an existing habit's name, description, or date.
    Only provided fields will be changed.
    """
    success = update_habit(old_name, new_name, new_description, new_date)
    if success:
        return {"message": f"Habit '{old_name}' updated successfully."}
    else:
        raise HTTPException(status_code=404, detail=f"Habit '{old_name}' not found.")