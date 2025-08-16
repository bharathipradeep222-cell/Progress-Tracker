import streamlit as st
import pandas as pd
from datetime import date
import os

FILE_NAME = "progress_tracker.csv"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=["Date", "Steps", "Calories", "Weight"])
    df.to_csv(FILE_NAME, index=False)

# Load data
df = pd.read_csv(FILE_NAME)

st.title("📈 Progress Tracker")
st.write("Track your steps, calories, and weight over time.")

# Inputs
steps = st.number_input("Steps walked today", min_value=0)
calories = st.number_input("Calories eaten today", min_value=0)
weight = st.number_input("Current weight (kg)", min_value=0.0, format="%.1f")

# Save button
if st.button("Save today's data"):
    today = date.today().isoformat()
    new_row = pd.DataFrame([[today, steps, calories, weight]],
                           columns=["Date", "Steps", "Calories", "Weight"])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)
    st.success("✅ Data saved successfully!")

# Show progress if there is data
if len(df) > 1:
    last_row = df.iloc[-1]
    prev_row = df.iloc[-2]
    st.subheader("📊 Progress since last entry")
    st.write(f"*Steps:* {last_row['Steps'] - prev_row['Steps']} change")
    st.write(f"*Calories:* {last_row['Calories'] - prev_row['Calories']} change")
    st.write(f"*Weight:* {last_row['Weight'] - prev_row['Weight']:.1f} kg change")

# Graphs
if not df.empty:
    st.subheader("📈 Steps Over Time")
    st.line_chart(df.set_index("Date")["Steps"])

    st.subheader("📉 Calories Over Time")
    st.line_chart(df.set_index("Date")["Calories"])

    st.subheader("⚖ Weight Over Time")
    st.line_chart(df.set_index("Date")["Weight"])
