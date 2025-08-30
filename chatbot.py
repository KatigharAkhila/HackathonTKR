import google.generativeai as genai

# ---------------- DIRECT API KEY SETUP ----------------
API_KEY = "AIzaSyD_4K6cl0JfgVpBtnT2zimHUKPKuIdWxnY"  # Replace with your Gemini API key
genai.configure(api_key=API_KEY)

# Use Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")

def finance_chatbot(user_input: str, user_type: str = "student") -> str:
    """
    Finance chatbot for different profiles.
    Args:
        user_input (str): User's question
        user_type (str): "student", "employee", or "business_owner"
    Returns:
        str: AI-generated financial advice
    """
    user_type = user_type.lower().replace(" ", "_")
    if user_type not in ["student", "employee", "business_owner"]:
        user_type = "student"  # default
    
    prompt = f"""
    You are a personal finance assistant named Kate.
    The user is a {user_type}.
    
    Task:
    - Understand their question carefully.
    - Provide detailed, clear, and practical financial advice.
    - Tailor the advice to the profile:
        * Student → budgeting tips, savings, managing education loans
        * Employee → tax planning, salary allocation, investments
        * Business owner → cash flow, business expenses, investment strategies
    
    Question: {user_input}
    """

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"⚠ Error generating reply: {e}"
