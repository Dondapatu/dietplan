import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("❌ ERROR: GROQ_API_KEY is not found in .env file.")
else:
    print(f"✅ Found API Key: {api_key[:5]}...{api_key[-5:]}")

try:
    print("🔄 Testing connection to Groq API...")
    llm = ChatGroq(
        api_key=api_key,
        model="llama-3.3-70b-versatile",
        temperature=0.0
    )
    response = llm.invoke("Say 'Hello, API is working!'")
    print("\n✅ API Response:")
    print(response.content)
except Exception as e:
    print("\n❌ Connection Failed!")
    print(f"Error: {e}")
