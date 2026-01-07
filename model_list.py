import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv('GOOGLE_API_KEYS')
if not api_key:
    raise ValueError('GOOGLE_API_KEY not found')

genai.configure(api_key= api_key)

print('Available Gemini Model')

for model in genai.list_models():
    if 'generateContent' in model.supported_generation_methods:
        print(f' - {model.name}')