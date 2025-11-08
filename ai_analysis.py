import ollama
import json

def analyze_habit(entry):
    """
    Uses local Ollama model (like llama3) to classify a habit as 'good' or 'bad'
    based on its long-term effect on discipline, productivity, and focus.
    """

# prompt
    prompt = f"""
You are an AI habit analyst.
Your task is to classify a daily habit based on its long-term impact
on discipline, productivity, and focus.

Habit name: {entry['name']}
Habit description: {entry['description']}

Respond ONLY with one word:
- 'good' if it supports long-term discipline/productivity
- 'bad' if it weakens discipline or wastes time
    """

    # -------------------------------
    # 2️⃣ Send to local Ollama model
    # -------------------------------
    try:
        response = ollama.chat(model="llama3", messages=[
            {"role": "system", "content": "You are a concise AI classifier."},
            {"role": "user", "content": prompt}
        ])

        # Extract text output from the model response
        ai_text = response['message']['content'].strip().lower()

        # -------------------------------
        # 3️⃣ Basic normalization
        # -------------------------------
        if "good" in ai_text:
            return "good"
        elif "bad" in ai_text:
            return "bad"
        else:
            return "unknown"

    except Exception as e:
        # Fallback in case Ollama isn’t running or errors occur
        print("AI analysis error:", e)
        return "error"