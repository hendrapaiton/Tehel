from dotenv import load_dotenv
import google.generativeai as genai
import os

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel(model_name="gemini-2.0-flash-lite")
response = model.generate_content("apakah permintaan ini berbayar atau gratis?")
print(response.text)
