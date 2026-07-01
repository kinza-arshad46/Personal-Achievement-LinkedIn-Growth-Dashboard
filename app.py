# ===================================================
# Personal Achievement + LinkedIn Growth Dashboard
# ===================================================

# pandas data handle karne ke liye
import pandas as pd

# streamlit dashboard banane ke liye
import streamlit as st

# graph banane ke liye
import matplotlib.pyplot as plt


# ---------------------------------------------------
# Dashboard title
# ---------------------------------------------------

st.set_page_config(
    page_title="Achievement Dashboard",
    layout="wide"
)

st.title("🏆 Personal Achievement & LinkedIn Growth Dashboard")

st.write("Apni learning journey aur LinkedIn growth ko track karein.")


# ---------------------------------------------------
# Data Load
# ---------------------------------------------------

# CSV file read kar rahe hain
data = pd.read_csv("data.csv")

# Metric ko index bana rahe hain
data = data.set_index("Metric")


# ---------------------------------------------------
# Values Extract
# ---------------------------------------------------

certificates = data.loc["Certificates", "Value"]
projects = data.loc["Projects", "Value"]
skills = data.loc["Skills", "Value"]
hours = data.loc["Learning_Hours", "Value"]

connections = data.loc["Connections", "Value"]
followers = data.loc["Followers", "Value"]
posts = data.loc["Posts", "Value"]
engagement = data.loc["Engagement_Rate", "Value"]


# ---------------------------------------------------
# Achievement Score
# ---------------------------------------------------

achievement_score = (
    certificates * 2
    + projects * 5
    + skills
    + hours // 10
)


# ---------------------------------------------------
# LinkedIn Score
# ---------------------------------------------------

linkedin_score = (
    connections
    + followers
    + posts * 5
    + engagement * 10
)


# ---------------------------------------------------
# KPI Cards
# ---------------------------------------------------

st.header("📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Certificates", certificates)

with col2:
    st.metric("Projects", projects)

with col3:
    st.metric("Skills", skills)

with col4:
    st.metric("Learning Hours", hours)


# ---------------------------------------------------
# LinkedIn KPIs
# ---------------------------------------------------

st.header("💼 LinkedIn Statistics")

col5, col6, col7, col8 = st.columns(4)

with col5:
    st.metric("Connections", connections)

with col6:
    st.metric("Followers", followers)

with col7:
    st.metric("Posts", posts)

with col8:
    st.metric("Engagement %", engagement)


# ---------------------------------------------------
# Scores
# ---------------------------------------------------

st.header("⭐ Performance Scores")

col9, col10 = st.columns(2)

with col9:

    st.subheader("Achievement Score")

    st.success(achievement_score)

with col10:

    st.subheader("LinkedIn Score")

    st.success(linkedin_score)


# ---------------------------------------------------
# Progress Bars
# ---------------------------------------------------

st.header("🎯 Goal Progress")

certificate_goal = 20
project_goal = 10

certificate_progress = certificates / certificate_goal
project_progress = projects / project_goal

st.write("Certificates Goal Progress")

st.progress(min(certificate_progress, 1.0))

st.write("Projects Goal Progress")

st.progress(min(project_progress, 1.0))


# ---------------------------------------------------
# Achievement Chart
# ---------------------------------------------------

st.header("📊 Achievement Overview")

achievement_data = {
    "Certificates": certificates,
    "Projects": projects,
    "Skills": skills,
}

fig, ax = plt.subplots()

ax.bar(
    achievement_data.keys(),
    achievement_data.values()
)

ax.set_title("Achievement Overview")

st.pyplot(fig)


# ---------------------------------------------------
# LinkedIn Chart
# ---------------------------------------------------

st.header("📈 LinkedIn Growth Overview")

linkedin_data = {
    "Connections": connections,
    "Followers": followers,
    "Posts": posts,
}

fig2, ax2 = plt.subplots()

ax2.bar(
    linkedin_data.keys(),
    linkedin_data.values()
)

ax2.set_title("LinkedIn Statistics")

st.pyplot(fig2)


# ---------------------------------------------------
# Growth Trend Simulation
# ---------------------------------------------------

st.header("🚀 Monthly Growth Trend")

months = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun"
]

growth = [
    100,
    150,
    220,
    310,
    420,
    followers
]

fig3, ax3 = plt.subplots()

ax3.plot(
    months,
    growth,
    marker="o"
)

ax3.set_title("Followers Growth Trend")

st.pyplot(fig3)


# ---------------------------------------------------
# Final Insights
# ---------------------------------------------------

st.header("📝 Dashboard Insights")

if achievement_score > 150:
    st.success("Excellent Learning Progress")
else:
    st.warning("Keep Building Skills & Projects")


if linkedin_score > 800:
    st.success("Strong LinkedIn Presence")
else:
    st.warning("Post More Content On LinkedIn")


st.balloons()

