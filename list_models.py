from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()  # load .env file

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

models = list(genai.list_models())
for model in models:
    print(model)
