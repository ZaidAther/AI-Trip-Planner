# travel_ai.py

import google.generativeai as genai

def configure_gemini(api_key: str):
    genai.configure(api_key=api_key)
    return genai.GenerativeModel('gemini-2.0-flash')

def suggest_country(model):
    prompt = "Suggest me one country which I should visit this summer. Output just the name:"
    response = model.generate_content(prompt)
    return response.text.strip()

def get_top_destinations(model, country):
    prompt = f"List the 10 best tourist destinations of {country}. Just give destination names in a numbered list."
    response = model.generate_content(prompt)
    return response.text.strip()

def generate_itinerary(model, country, days, budget, travel_style, group_type, dietary, activities, destinations, start_date):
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
    response = model.generate_content(prompt)
    return response.text.strip()
