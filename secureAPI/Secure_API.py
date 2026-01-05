from dotenv import load_dotenv
import os
import requests

load_dotenv()

api_key = os.getenv("API_KEY")

HEADERS = {
    "Authorization": f"Bearer {api_key}"
}

url = "https://api.example.com/secure-data"

response = requests.get(url, headers=HEADERS)

if response.status_code == 200:
    print(response.json())
else:
    print("Error:", response.status_code, response.text)
