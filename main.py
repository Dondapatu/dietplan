from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import re

load_dotenv()  # 👈 LOAD .env FILE

llm_resto = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile",
    temperature=0.0
)


prompt_template_resto = PromptTemplate(
    input_variables=[
        'age', 'gender', 'weight', 'height',
        'veg_or_nonveg', 'disease', 'region',
        'allergics', 'foodtype'
    ],
    template=(
        "Diet Recommendation System:\n"
        "Provide output strictly in this format:\n\n"
        "Restaurants:\n"
        "- name1\n- name2\n- name3\n- name4\n- name5\n- name6\n\n"
        "Breakfast:\n"
        "- item1\n- item2\n- item3\n- item4\n- item5\n- item6\n\n"
        "Dinner:\n"
        "- item1\n- item2\n- item3\n- item4\n- item5\n\n"
        "Workouts:\n"
        "- workout1\n- workout2\n- workout3\n- workout4\n- workout5\n- workout6\n\n"
        "Criteria:\n"
        "Age: {age}, Gender: {gender}, Weight: {weight} kg, Height: {height} ft, "
        "Vegetarian: {veg_or_nonveg}, Disease: {disease}, Region: {region}, "
        "Allergics: {allergics}, Food Preference: {foodtype}.\n"
    )
)

chain = LLMChain(llm=llm_resto, prompt=prompt_template_resto)

input_data = {
    "age": 25,
    "gender": "male",
    "weight": 71,
    "height": 6,
    "veg_or_nonveg": "non-veg",
    "disease": "none",
    "region": "India (Kolkata)",
    "allergics": "none",
    "foodtype": "Bengali",
}

result = chain.run(input_data)

def extract(section):
    match = re.search(rf"{section}:\s*(.*?)\n\n", result, re.DOTALL)
    if not match:
        return []
    return [line.strip("- ") for line in match.group(1).splitlines() if line.strip()]

print("\nRecommended Restaurants:")
print("\n".join(extract("Restaurants")))

print("\nRecommended Breakfast:")
print("\n".join(extract("Breakfast")))

print("\nRecommended Dinner:")
print("\n".join(extract("Dinner")))

print("\nRecommended Workouts:")
print("\n".join(extract("Workouts")))
