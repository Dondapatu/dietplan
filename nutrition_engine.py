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
    temperature=0.2
)

# Define the Prompt
NUTRITION_PROMPT = """
You are a top-tier Certified Clinical Dietician and Sports Nutritionist.
Your goal is to create a highly detailed, medically accurate, and region-specific weekly meal plan for a user.

User Profile:
- Age: {age}
- Gender: {gender}
- Height: {height} cm
- Weight: {weight} kg
- BMI: {bmi}
- Goal: {goal}
- Daily Calorie Target: {calories} kcal
- Region: {region}
- Diet Preference: {veg_or_nonveg}
- Food Type Preference: {foodtype}
- Medical Conditions: {disease}
- Allergies: {allergics}

INSTRUCTIONS:
1. STRICTLY follow the daily calorie target.
2. Provide a 7-day plan (Monday to Sunday).
3. Each day must have: Breakfast, Lunch, Dinner, Snack.
4. Use REAL INDIAN FOOD names (e.g., "Paneer Bhurji", "Masoor Dal Tadka"). 
   - Avoid generic terms like "Salad" or "Soup" unless specified with ingredients.
5. For each meal, provide:
   - Food Item Name
   - Portion Size (grams/cups/count)
   - Calories (approx)
   - Protein (g)
   - Carbs (g)
   - Fats (g)
6. Ensure variety. Do not repeat the same meal every day.
7. Consider their disease (`{disease}`) and allergies (`{allergics}`) strictly. 
   - Example: If Diabetes, avoid high sugar/simple carbs.
   - Example: If High BP, avoid high sodium/pickles/papads.

OUTPUT FORMAT (JSON ONLY):
Return proper JSON. Do not wrap in markdown code blocks like ```json.
{{
  "weekly_plan": {{
    "Monday": {{
      "breakfast": {{ "food": "...", "portion": "...", "calories": 0, "protein": 0, "carbs": 0, "fats": 0 }},
      "lunch": {{ "food": "...", "portion": "...", "calories": 0, "protein": 0, "carbs": 0, "fats": 0 }},
      "snack": {{ "food": "...", "portion": "...", "calories": 0, "protein": 0, "carbs": 0, "fats": 0 }},
      "dinner": {{ "food": "...", "portion": "...", "calories": 0, "protein": 0, "carbs": 0, "fats": 0 }}
    }},
    ... (Tue-Sun)
  }},
  "total_macros_avg": {{
    "protein": "0g",
    "carbs": "0g",
    "fats": "0g"
  }}
}}
"""

def generate_diet_plan(profile):
    """
    Generates a structured diet plan using Groq LLM.
    """
    try:
        prompt = PromptTemplate(
            template=NUTRITION_PROMPT,
            input_variables=["age", "gender", "height", "weight", "bmi", "goal", "calories", "region", "veg_or_nonveg", "foodtype", "disease", "allergics"]
        )
        
        chain = prompt | llm | JsonOutputParser()
        
        response = chain.invoke(profile)
        return response

    except Exception as e:
        print(f"\n❌ Error generating diet plan: {e}")
        # Note: In a real app, use the logging module.
        import traceback
        traceback.print_exc()
        return None
