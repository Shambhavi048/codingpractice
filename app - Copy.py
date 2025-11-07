import streamlit as st
import pandas as pd
import os

# ------------------------------------------------------------
# 🌟 Page Configuration
# ------------------------------------------------------------
st.set_page_config(page_title="Study Progress Tracker", page_icon="📘", layout="wide")
st.title("📘 Study Progress Tracker")
st.write("Track your daily learning progress easily!")

# ------------------------------------------------------------
# 🗂️ Local Data Handling
# ------------------------------------------------------------
DATA_FILE = "study_data.csv"

# If no local CSV exists, create one with sample data
if not os.path.exists(DATA_FILE):
    sample_data = {
        "Day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
        "Topic": ["Loops", "Strings", "Arrays", "Functions", "OOP"],
        "Problems_Solved": [8, 12, 6, 10, 7],
        "Time_Spent(min)": [60, 45, 30, 50, 40],
        "Difficulty_Level": ["Medium", "Hard", "Easy", "Medium", "Hard"],
        "Remarks": [
            "Revise basics",
            "Good progress",
            "Need more practice",
            "Excellent understanding",
            "Consistent effort"
        ]
    }
    df = pd.DataFrame(sample_data)
    df.to_csv(DATA_FILE, index=False)
else:
    df = pd.read_csv(DATA_FILE)

# ------------------------------------------------------------
# 🧮 Add New Study Entry
# ------------------------------------------------------------
st.sidebar.header("➕ Add a New Entry")

with st.sidebar.form("add_entry_form"):
    day = st.selectbox("Day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    topic = st.text_input("Topic", "")
    problems_solved = st.number_input("Problems Solved", min_value=0, step=1)
    time_spent = st.number_input("Time Spent (minutes)", min_value=0, step=5)
    difficulty = st.selectbox("Difficulty Level", ["Easy", "Medium", "Hard"])
    remarks = st.text_input("Remarks", "")
    submitted = st.form_submit_button("Add Entry")

    if submitted:
        new_row = {
            "Day": day,
            "Topic": topic,
            "Problems_Solved": problems_solved,
            "Time_Spent(min)": time_spent,
            "Difficulty_Level": difficulty,
            "Remarks": remarks
        }
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv(DATA_FILE, index=False)
        st.sidebar.success("✅ New entry added successfully!")

# ------------------------------------------------------------
# 🔍 Display Data
# ------------------------------------------------------------
st.subheader("📊 Study Data")
st.dataframe(df, use_container_width=True)

# ------------------------------------------------------------
# 📈 Summary Statistics
# ------------------------------------------------------------
st.subheader("📈 Summary Statistics")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Problems Solved", int(df["Problems_Solved"].sum()))
with col2:
    st.metric("Total Time Spent (min)", int(df["Time_Spent(min)"].sum()))
with col3:
    common_diff = df["Difficulty_Level"].value_counts().idxmax()
    st.metric("Most Common Difficulty", common_diff)

# ------------------------------------------------------------
# 📉 Visual Insights
# ------------------------------------------------------------
st.subheader("📉 Visual Insights")

tab1, tab2 = st.tabs(["Problems Solved", "Time Spent"])
with tab1:
    st.bar_chart(df.set_index("Day")["Problems_Solved"])
with tab2:
    st.line_chart(df.set_index("Day")["Time_Spent(min)"])

# ------------------------------------------------------------
# 🗒️ Remarks Section
# ------------------------------------------------------------
st.subheader("🗒️ Remarks Summary")
for i, row in df.iterrows():
    st.markdown(f"**{row['Day']} ({row['Topic']}):** {row['Remarks']}")

st.success("✅ Data successfully loaded and displayed!")
