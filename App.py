# app.py

import os

import streamlit as st
from travel_ai import configure_gemini, suggest_country, get_top_destinations, generate_itinerary

# --- Configuration ---
# The key is read from the environment or Streamlit secrets, never hard-coded.
API_KEY = os.getenv("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY", None)
if not API_KEY:
    st.error("Set GEMINI_API_KEY as an environment variable or in .streamlit/secrets.toml.")
    st.stop()
model = configure_gemini(API_KEY)

st.set_page_config(page_title="AI-Powered Travel Planner", layout="wide")

st.title("🌍 AI-Powered Travel Planner")
st.write("Plan a personalized travel itinerary powered by Google's Gemini LLM. Enter your preferences below to get started.")

with st.expander("ℹ️ How it works"):
    st.markdown("""
    - Get destination suggestions or enter your own.
    - Specify your travel style, budget, and dates.
    - Receive a day-by-day itinerary with top sights and local tips.
    """)

col1, col2 = st.columns(2)

with col1:
    country_input = st.text_input("Destination Country (leave blank for AI suggestion):")
    travel_style = st.selectbox("Travel Style", ["Adventure", "Relaxation", "Family", "Solo", "Cultural", "Nature"])
    group_type = st.selectbox("Traveling as", ["Solo", "Couple", "Family", "Group"])
    start_date = st.date_input("Start Date")
    days = st.slider("Trip Duration (days)", min_value=3, max_value=21, value=7)
    budget = st.number_input("Total Budget (USD)", min_value=100, max_value=20000, value=2000, step=50)
    dietary = st.text_input("Dietary Restrictions (optional):")
    activities = st.multiselect(
        "Preferred Activities",
        ["Sightseeing", "Hiking", "Museums", "Nightlife", "Shopping", "Food", "Nature", "Sports"]
    )

with col2:
    st.image("travel-banner.png", use_container_width=True)

if st.button("✈️ Generate Travel Plan"):
    with st.spinner("Planning your perfect trip..."):
        # Step 1: Get or Suggest Country
        if country_input.strip() == "":
            country = suggest_country(model)
        else:
            country = country_input.strip()

        # Step 2: Get Top Destinations
        destinations = get_top_destinations(model, country)

        # Step 3: Generate Optimized Trip Plan
        trip_plan = generate_itinerary(
            model, country, days, budget, travel_style, group_type, dietary, activities, destinations, start_date
        )

        # Display Results
        st.success(f"Recommended Country: {country}")
        st.subheader("🏞️ Top 10 Tourist Destinations")
        st.text(destinations)
        st.subheader(f"🗓️ {days}-Day Travel Itinerary")
        st.text(trip_plan)

st.markdown("---")
st.caption("Built professionally with ❤️ using Streamlit + Gemini AI")
