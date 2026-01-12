def calculate_bmi(weight_kg, height_cm):
    """
    Calculate Body Mass Index (BMI).
    Formula: weight (kg) / [height (m)]^2
    """
    if height_cm <= 0:
        return 0
    height_m = height_cm / 100
    return round(weight_kg / (height_m ** 2), 2)


def calculate_bmr(weight_kg, height_cm, age, gender):
    """
    Calculate Basal Metabolic Rate (BMR) using Mifflin-St Jeor Equation.
    Men: (10 × weight) + (6.25 × height) - (5 × age) + 5
    Women: (10 × weight) + (6.25 × height) - (5 × age) - 161
    """
    try:
        if str(gender).lower().strip() in ['male', 'm', 'man']:
            bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5
        else:
            bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161
        return int(bmr)
    except Exception:
        return 1500  # Fallback default


def calculate_tdee(bmr, activity_level="sedentary"):
    """
    Calculate Total Daily Energy Expenditure (TDEE).
    Values:
    - Sedentary (little or no exercise): 1.2
    - Lightly active (light exercise/sports 1-3 days/week): 1.375
    - Moderately active (moderate exercise/sports 3-5 days/week): 1.55
    - Very active (hard exercise/sports 6-7 days/week): 1.725
    - Super active (very hard exercise, physical job, or training twice a day): 1.9
    """
    multipliers = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "heavy": 1.9
    }
    
    level = activity_level.lower().strip()
    multiplier = multipliers.get(level, 1.2)  # Default to sedentary
    return int(bmr * multiplier)


def calculate_net_calories(tdee, goal):
    """
    Adjust TDEE based on User Goal.
    - Weight Loss: -500 kcal (Deficit)
    - Weight Gain: +500 kcal (Surplus)
    - Muscle Gain: +250 kcal (Lean Surplus)
    - Maintenance: +0 kcal
    """
    goal = goal.lower().strip().replace(" ", "_")
    
    if "loss" in goal:
        return tdee - 500
    elif "weight_gain" in goal or "bulk" in goal:
        return tdee + 500
    elif "muscle" in goal or "lean" in goal:
        return tdee + 250
    else:
        return tdee  # Maintenance
