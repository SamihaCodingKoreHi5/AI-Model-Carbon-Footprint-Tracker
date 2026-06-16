import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Title
st.title("🌍 AI Model Carbon Footprint Tracker")

# Load Dataset
df = pd.read_csv("data/ai_models.csv")

# Show Dataset
st.subheader("AI Models Dataset")
st.dataframe(df)

# Dropdown Selection
st.subheader("Select an AI Model")

selected_model = st.selectbox(
    "Choose a Model",
    df["Model"]
)

# Selected Model Data
model_data = df[df["Model"] == selected_model].iloc[0]

# Environmental Impact Metrics
st.subheader("Environmental Impact")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "⚡ Energy Usage (kWh)",
        model_data["Energy_kWh"]
    )

    st.metric(
        "💧 Water Consumption (Liters)",
        model_data["Water_Liters"]
    )

with col2:
    st.metric(
        "🌫️ Carbon Emission (kg CO₂)",
        model_data["Carbon_kg"]
    )

    st.metric(
        "🌱 Sustainability Score",
        model_data["Sustainability_Score"]
    )

# Carbon Emission Chart
st.subheader("📊 Carbon Emission Comparison")

fig, ax = plt.subplots()

ax.bar(
    df["Model"],
    df["Carbon_kg"]
)

ax.set_xlabel("AI Models")
ax.set_ylabel("Carbon Emission (kg CO₂)")
ax.set_title("Carbon Emission by AI Model")

st.pyplot(fig)

# Eco-Friendly Model
st.subheader("🏆 Most Eco-Friendly AI Model")

best_model = df.loc[
    df["Sustainability_Score"].idxmax()
]

st.success(
    f"{best_model['Model']} is the most eco-friendly AI model with a sustainability score of {best_model['Sustainability_Score']}."
)

# Footer
st.markdown("---")
st.write("Built with Python, Pandas, Streamlit, and Sustainability Analytics")
