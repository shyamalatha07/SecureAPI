from dotenv import load_dotenv
import os

load_dotenv()  # loads .env file

api_key = os.getenv("API_KEY")
print("API KEY:", api_key)
