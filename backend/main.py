from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import random

app = FastAPI()

# Allow frontend to fetch
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load dataset
df = pd.read_csv("star_dataset.csv")

# Strip column spaces just in case
df.columns = df.columns.str.strip()

# Use exact column names from your CSV
lum_col = "Luminosity (L/Lo)"

# Ensure luminosity is numeric
df[lum_col] = pd.to_numeric(df[lum_col], errors="coerce")
df = df.dropna(subset=[lum_col])

@app.get("/analyze")
def analyze_data():
    results = []

    sample_df = df.head(20)  # first 20 stars for demo

    for _, row in sample_df.iterrows():
        luminosity = float(row[lum_col])
        # Simulate multi-night variation
        simulated_previous = luminosity * random.uniform(0.8, 1.2)
        brightness_change = abs(luminosity - simulated_previous)

        # Confidence scoring
        confidence_score = brightness_change * 5

        if confidence_score > 50:
            confidence_level = "High"
            explanation = "Significant luminosity variation detected."
        elif confidence_score > 20:
            confidence_level = "Medium"
            explanation = "Moderate brightness fluctuation observed."
        else:
            confidence_level = "Low"
            explanation = "Minor variation. Likely stable star."

        results.append({
            "object_id": row["Name"],
            "brightness_change": round(brightness_change, 2),
            "confidence_score": round(confidence_score, 2),
            "confidence_level": confidence_level,
            "explanation": explanation
        })

    # Sort by confidence descending
    results.sort(key=lambda x: x["confidence_score"], reverse=True)

    # Add rank
    for i, item in enumerate(results):
        item["rank"] = i + 1

    return results
