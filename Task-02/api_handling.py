
import os
import requests
from dotenv import load_dotenv
import json

# Load environment variables from .env file
load_dotenv()

# Read API key
api_key = os.getenv("API_KEY")

print("API Key loaded:", api_key is not None)

# API URL
url = "https://jsonplaceholder.typicode.com/users"

try:
    # Send GET request with 5 seconds timeout
    response = requests.get(url, timeout=5)

    # Check response status
    response.raise_for_status()

    # Convert response into JSON
    users = response.json()

    # Print first 3 users
    print("\nFirst 3 Users:")

    for user in users[:3]:
        print(user["id"], "-", user["name"], "-", user["email"])

    # Read nested JSON field using get()
    user_details = []

    for user in users:
        address = user.get("address", {})
        city = address.get("city", "")

        user_details.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "city": city
        })

    # Save nested JSON results
    with open("users.json", "w") as file:
        json.dump(user_details, file, indent=4)

    print("\nUsers data saved successfully!")

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.RequestException as error:
    print("Request Error:", error)


# Check 404 error
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

except requests.exceptions.Timeout:
    print("404 request timed out")

except requests.exceptions.ConnectionError:
    print("Connection failed while checking 404")
