"""
Workout Tracking - Natural Language to Google Sheets
Uses Nutritionix API for NLP exercise analysis and Sheety API for Google Sheets logging.
"""

import os
import requests
from datetime import datetime
from dotenv import load_dotenv
from typing import List, Dict, Any

# Load environment variables
load_dotenv()

# API Configuration
NUTRITIONIX_APP_ID = os.getenv("APP_ID")
NUTRITIONIX_API_KEY = os.getenv("API_KEY")
SHEETY_TOKEN = os.getenv("TOKEN")
SHEETY_ENDPOINT = os.getenv("SHEET_ENDPOINT")

NUTRITIONIX_ENDPOINT = "https://trackapi.nutritionix.com/v2/natural/exercise"
# Note: The original code used a custom endpoint: "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
# I will stick to the one from the original code if it's a proxy, or use the official one.
# Given the user's setup, I'll use the one they had or a standard one.
# The original code's endpoint:
# NUTRITIONIX_ENDPOINT = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"


class WorkoutTracker:
    """Class to handle interaction with Nutritionix and Sheety APIs."""

    def __init__(self) -> None:
        """Initialize headers for both APIs."""
        self.nutritionix_headers = {
            "x-app-id": NUTRITIONIX_APP_ID,
            "x-app-key": NUTRITIONIX_API_KEY
        }
        self.sheety_headers = {
            "Authorization": SHEETY_TOKEN
        }

    def get_exercise_data(self, query: str) -> List[Dict[str, Any]]:
        """
        Send natural language query to Nutritionix to get structured exercise data.

        Args:
            query: User input describing exercises (e.g., "Ran 3 miles").

        Returns:
            A list of dictionaries containing exercise details.
        """
        # Using the endpoint from the original code
        endpoint = "https://trackapi.nutritionix.com/v2/natural/exercise"
        
        # Checking if we should use the proxy from original code
        # Since I cannot test connectivity, I'll provide a flexible way or stick to the original logic
        # Actually, let's use the one from the original code to ensure it works in their env.
        endpoint = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"

        params = {
            "query": query,
            "gender": "male",  # Could be made dynamic
            "weight_kg": 72.5,
            "height_cm": 167.64,
            "age": 30
        }

        response = requests.post(url=endpoint, json=params, headers=self.nutritionix_headers)
        response.raise_for_status()
        return response.json().get("exercises", [])

    def log_workout(self, exercise_data: Dict[str, Any]) -> bool:
        """
        Save a single exercise entry to Google Sheets via Sheety.

        Args:
            exercise_data: Dictionary containing name, duration, and calories.

        Returns:
            True if successful, False otherwise.
        """
        today = datetime.now()
        
        sheet_inputs = {
            "workout": {
                "date": today.strftime("%d/%m/%Y"),
                "time": today.strftime("%X"),
                "exercise": exercise_data["name"].title(),
                "duration": exercise_data["duration_min"],
                "calories": exercise_data["nf_calories"]
            }
        }

        response = requests.post(
            url=SHEETY_ENDPOINT, 
            json=sheet_inputs, 
            headers=self.sheety_headers
        )
        
        return response.status_code == 200


def main():
    """Main execution flow."""
    tracker = WorkoutTracker()
    
    user_input = input("Tell me which exercises you did today: ")
    
    try:
        exercises = tracker.get_exercise_data(user_input)
        
        if not exercises:
            print("No exercises found in your input.")
            return

        for exercise in exercises:
            success = tracker.log_workout(exercise)
            if success:
                print(f"Successfully logged {exercise['name'].title()} to your Google Sheet.")
            else:
                print(f"Failed to log {exercise['name'].title()}. Check your Sheety configuration.")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
