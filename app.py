import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import time
from model import train_model

st.set_page_config(page_title="Workforce Allocation System",
                   page_icon="🤖",
                   layout="wide")

# ---------------- LOAD DATA ----------------
data = pd.read_csv("data.csv")
model = train_model()

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- LOGIN PAGE ----------------
if not st.session_state.logged_in:

    st.title("🔐 Employee Login")

    emp_id = st.text_input("Enter Employee ID")
    name = st.text_input("Enter Name")

    if st.button("Login"):
        if emp_id.isdigit():
            emp_id = int(emp_id)
            user = data[(data["EmployeeID"] == emp_id) & 
                        (data["Name"].str.lower() == name.lower())]

            if not user.empty:
                st.session_state.logged_in = True
                st.session_state.user = user.iloc[0]
                st.success("Login Successful ✅")
                st.rerun()
            else:
                st.error("Invalid Employee ID or Name ❌")
        else:
            st.error("Employee ID must be number")

# ---------------- DASHBOARD AFTER LOGIN ----------------
else:

    user = st.session_state.user

    st.title("🤖 Intelligent Workforce Allocation System")

    st.sidebar.header("Navigation")
    page = st.sidebar.radio("Go to", 
                            ["My Schedule", "All Employees", "Prediction Dashboard"])

    # ---------------- MY SCHEDULE ----------------
    if page == "My Schedule":
        st.header("👤 My Work Details")

        st.write(f"**Employee ID:** {user['EmployeeID']}")
        st.write(f"**Name:** {user['Name']}")
        st.write(f"**Skill Level:** {user['SkillLevel']}")
        st.write(f"**Experience:** {user['Experience']} Years")
        st.write(f"**Machine Required Skill:** {user['MachineRequiredSkill']}")
        st.write(f"**Production Demand:** {user['ProductionDemand']}")
        st.success(f"🕒 Assigned Work Schedule: {user['WorkSchedule']}")

    # ---------------- ALL EMPLOYEES ----------------
    elif page == "All Employees":
        st.header("📊 Overall Employee Details")
        st.dataframe(data)

        fig, ax = plt.subplots()
        ax.scatter(data["SkillLevel"], data["Experience"])
        ax.set_xlabel("Skill Level")
        ax.set_ylabel("Experience")
        st.pyplot(fig)

    # ---------------- PREDICTION ----------------
    elif page == "Prediction Dashboard":
        st.header("🚀 Workforce Prediction")

        skill = st.slider("Skill Level", 1, 10)
        experience = st.slider("Experience (Years)", 0, 20)
        machine_skill = st.slider("Machine Required Skill", 1, 10)

        if st.button("Predict Production Capability"):
            with st.spinner("Analyzing..."):
                time.sleep(2)
                prediction = model.predict([[skill, experience, machine_skill]])

            st.success(f"Predicted Production Score: {prediction[0]:.2f}")

    # ---------------- LOGOUT ----------------
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

# 🔽 GRAPH SECTION (Add Here)

st.subheader("Skill vs Experience Graph")

fig, ax = plt.subplots()
ax.scatter(data["SkillLevel"], data["Experience"])
ax.set_xlabel("Skill Level")
ax.set_ylabel("Experience")
ax.set_title("Worker Skill vs Experience")

st.pyplot(fig)