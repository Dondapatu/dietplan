from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import logging
import os
from calculations import calculate_bmi, calculate_bmr, calculate_tdee, calculate_net_calories
from nutrition_engine import generate_diet_plan
from workout_engine import generate_workout_plan

# Load Environment Variables
load_dotenv()

# Setup Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    try:
        # 1. Extract Data from Form
        age = int(request.form.get("age", 25))
        gender = request.form.get("gender", "Male")
        weight = float(request.form.get("weight", 70))
        height_inches = float(request.form.get("height", 67))
        height = height_inches * 2.54  # Convert Inches to CM
        veg_or_nonveg = request.form.get("veg_or_nonveg", "Non-Vegetarian")
        disease = request.form.get("disease", "None")
        region = request.form.get("region", "India")
        allergics = request.form.get("allergics", "None")
        foodtype = request.form.get("foodtype", "North Indian")
        
        # New Field: Goal & Activity Level (Handle defaults if not in current HTML yet)
        goal = request.form.get("goal", "Maintenance") 
        activity_level = request.form.get("activity_level", "moderate")

        logging.info(f"Received Request: Age={age}, Goal={goal}, Region={region}")

        # 2. Perform Calculations
        bmi = calculate_bmi(weight, height)
        bmr = calculate_bmr(weight, height, age, gender)
        tdee = calculate_tdee(bmr, activity_level)
        target_calories = calculate_net_calories(tdee, goal)

        user_profile = {
            "age": age,
            "gender": gender,
            "height": height,
            "weight": weight,
            "bmi": bmi,
            "goal": goal,
            "calories": target_calories,
            "region": region,
            "veg_or_nonveg": veg_or_nonveg,
            "foodtype": foodtype,
            "disease": disease,
            "allergics": allergics,
            "activity_level": activity_level
        }

        # 3. Generate AI Plans
        diet_plan = generate_diet_plan(user_profile)
        workout_plan = generate_workout_plan(user_profile)

        # 4. Render Result
        return render_template(
            "result.html",
            user_profile=user_profile,
            diet_plan=diet_plan,
            workout_plan=workout_plan
        )
    
    except Exception as e:
        logging.error(f"Error in recommendation: {e}")
        return jsonify({"error": "An error occurred while processing your request.", "details": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
