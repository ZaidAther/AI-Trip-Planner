# 🌍 AI Trip Planner

> A personalized travel itinerary generator built on Google Gemini. Tell it your style, budget, dates and interests, and get a realistic day-by-day plan.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Gemini](https://img.shields.io/badge/Google-Gemini-8E75B2)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B)

## ✨ Features

- **Destination suggestions.** Leave the country blank and the AI suggests one.
- **Personal preferences:** travel style (adventure, relaxation, cultural and more), group type, trip length (3–21 days), total budget, dietary restrictions and preferred activities.
- **Three-step planning pipeline.** Gemini first picks a country, then finds its top 10 destinations, then builds a practical itinerary from them. It skips places that don't fit, keeps travel time low, and adds a time slot for each activity.

## 🧱 How it works

```mermaid
flowchart LR
    A[User preferences] --> B{Country given?}
    B -->|no| C[Gemini: suggest a country]
    B -->|yes| D[Gemini: top 10 destinations]
    C --> D
    D --> E[Gemini: day-by-day itinerary<br/>budget · style · diet · activities]
    E --> F[Streamlit UI]
```

## 🚀 Quick start

```bash
git clone https://github.com/ZaidAther/AI-Trip-Planner.git
cd AI-Trip-Planner
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Get a free Gemini API key at <https://aistudio.google.com/apikey>, then either set an environment variable:

```bash
# Windows (PowerShell)
$env:GEMINI_API_KEY="your-key"
# macOS / Linux
export GEMINI_API_KEY="your-key"
```

or create `.streamlit/secrets.toml` (it's git-ignored) containing `GEMINI_API_KEY = "your-key"`.

```bash
streamlit run App.py
```

| Variable | Required | Default |
|---|---|---|
| `GEMINI_API_KEY` | yes | none |
| `GEMINI_MODEL` | no | `gemini-3.5-flash-lite` |

## 📁 Project structure

```
├── App.py             # Streamlit UI
├── travel_ai.py       # Gemini prompts: country, destinations, itinerary
├── travel-banner.png
└── requirements.txt
```

## 🛠️ Tech stack

Python · Streamlit · Google Gemini (`google-genai` SDK) · prompt chaining
