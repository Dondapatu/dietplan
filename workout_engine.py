import os
import json
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

# Initialize LLM
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile",
    temperature=0.3
)

# Define the Prompt
WORKOUT_PROMPT = """
You are an elite Fitness Coach and Personal Trainer.
Create a structured workout plan based on the user's goal and profile.

User Profile:
- Age: {age}
- Gender: {gender}
- Weight: {weight} kg
- BMI: {bmi}
- Goal: {goal} ("Weight Loss", "Muscle Gain", etc.)
- Activity Level: {activity_level}

INSTRUCTIONS:
1. Choose a split strictly based on the goal:
   - Weight Loss -> Cardio + HIIT + Full Body Strength (4-5 days)
   - Muscle Gain -> Push/Pull/Legs or Upper/Lower (5-6 days)
   - Maintenance -> Balanced Mix (3-4 days)
2. Day-wise plan (Monday - Sunday). Include Rest Days.
3. For each exercise, specify:
   - Sets and Reps (e.g., "3 sets x 12 reps") or Duration (e.g., "20 mins")
   - Calories Burned (Approx)
4. Add a "Recovery Tip" for each day.

OUTPUT FORMAT (JSON ONLY):
Return proper JSON. Do not wrap in markdown code blocks like ```json.
{{
  "schedule": {{
    "Monday": {{
      "focus": "Legs & Cardio",
      "exercises": [
        {{ "name": "Squats", "sets_reps": "3x12", "calories_burn": 50 }},
        {{ "name": "Treadmill Run", "sets_reps": "15 mins", "calories_burn": 150 }}
      ],
      "recovery_tip": "Stretch hamstrings."
    }},
    ... (Tue-Sun)
  }}
}}
"""

def generate_workout_plan(profile):
    """
    Generates a structured workout plan using Groq LLM.
    """
    try:
        prompt = PromptTemplate(
            template=WORKOUT_PROMPT,
            input_variables=["age", "gender", "weight", "bmi", "goal", "activity_level"]
        )
        
        chain = prompt | llm | JsonOutputParser()
        
        response = chain.invoke(profile)
        return response

    except Exception as e:
        print(f"\n❌ Error generating workout plan: {e}")
        import traceback
        traceback.print_exc()
        return None
