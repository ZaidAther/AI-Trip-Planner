# travel_ai.py

import os

from google import genai

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def configure_gemini(api_key: str):
    return genai.Client(api_key=api_key)


def _ask(client, prompt: str) -> str:
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return (response.text or "").strip()


def suggest_country(client):
    return _ask(client, "Suggest me one country which I should visit this summer. Output just the name:")


def get_top_destinations(client, country):
    return _ask(client, f"List the 10 best tourist destinations of {country}. Just give destination names in a numbered list.")


def generate_itinerary(client, country, days, budget, travel_style, group_type, dietary, activities, destinations, start_date):
    prompt = (
        f"Create a {days}-day travel itinerary for {country} starting on {start_date}, "
        f"with a total budget of ${budget}. "
        f"Travel style: {travel_style}. Traveling as: {group_type}. "
        f"Dietary restrictions: {dietary if dietary else 'None'}. "
        f"Preferred activities: {', '.join(activities) if activities else 'No specific preferences'}. "
        f"Select the best combination of must-visit places from the following list: {destinations}. "
        f"Do not include all 10 if not practical. Ensure a realistic, enjoyable experience with minimal travel time. "
        f"Format the schedule day by day with estimated time slots for each activity. "
        f"Only return the itinerary without extra explanations."
    )
    return _ask(client, prompt)
