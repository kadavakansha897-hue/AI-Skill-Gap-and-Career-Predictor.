import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI Career Dashboard",
    page_icon="🎓",
    layout="wide"
)

df = pd.read_csv("ai project.csv")

st.title("🎓 AI Career Dashboard")
st.write("Skill Gap and Career Analysis")

st.sidebar.header("Career Filter")

careers = sorted(df["Target_Career"].unique())

selected_career = st.sidebar.selectbox(
    "Select Target Career",
    ["All"] + careers
)

if selected_career == "All":
    data = df
else:
    data = df[df["Target_Career"] == selected_career]

st.subheader("📊 Overview")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Total Students", f"{len(data):,}")

with c2:
    st.metric("Average CGPA", round(data["CGPA"].mean(), 2))

with c3:
    st.metric(
        "Career Readiness",
        round(data["Career_Readiness_Score"].mean(), 2)
    )

with c4:
    st.metric(
        "Skill Gap",
        round(data["Skill_Gap_Score"].mean(), 2)
    )

st.divider()

st.subheader("💼 Target Career Distribution")

career_count = data["Target_Career"].value_counts()

fig1, ax1 = plt.subplots(figsize=(10, 5))
career_count.plot(kind="bar", ax=ax1)
ax1.set_xlabel("Career")
ax1.set_ylabel("Students")
ax1.set_title("Target Career Distribution")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
st.pyplot(fig1)

st.subheader("📈 Readiness Level")

readiness_count = data["Readiness_Level"].value_counts()

fig2, ax2 = plt.subplots(figsize=(8, 5))
readiness_count.plot(kind="bar", ax=ax2)
ax2.set_xlabel("Readiness Level")
ax2.set_ylabel("Students")
ax2.set_title("Career Readiness Level")
plt.xticks(rotation=30)
plt.tight_layout()
st.pyplot(fig2)

st.subheader("🧠 Skill Analysis")

skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Communication",
    "Problem_Solving",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

skill_average = data[skills].mean().sort_values()

fig3, ax3 = plt.subplots(figsize=(10, 7))
skill_average.plot(kind="barh", ax=ax3)
ax3.set_xlabel("Average Skill Score")
ax3.set_ylabel("Skill")
ax3.set_title("Average Skill Level")
plt.tight_layout()
st.pyplot(fig3)

st.subheader("🏆 Top 10 Skills")

top_skills = skill_average.sort_values(ascending=False).head(10)

fig4, ax4 = plt.subplots(figsize=(10, 5))
top_skills.plot(kind="bar", ax=ax4)
ax4.set_xlabel("Skill")
ax4.set_ylabel("Average Score")
ax4.set_title("Top 10 Skills")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
st.pyplot(fig4)

st.subheader("👨‍🎓 Student Data")

display_columns = [
    "Student_ID",
    "Age",
    "Gender",
    "Education",
    "Specialization",
    "CGPA",
    "Target_Career",
    "Career_Readiness_Score",
    "Skill_Gap_Score",
    "Readiness_Level"
]

st.dataframe(
    data[display_columns].head(100),
    use_container_width=True
)

st.subheader("⬇️ Download Filtered Data")

csv_data = data.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download CSV",
    csv_data,
    "career_analysis.csv",
    "text/csv"
)

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AI Skill Gap & Career Predictor",
    page_icon="🎓",
    layout="wide"
)

df = pd.read_csv("ai project.csv")

st.sidebar.title("🎓 AI Career System")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📊 Data Analysis",
        "🧠 Skill Gap Analysis",
        "🎯 Career Predictor",
        "👨‍🎓 Student Analysis",
        "📈 Career Insights",
        "📁 Dataset"
    ]
)

if page == "🏠 Home":
    st.title("🎓 AI Skill Gap & Career Predictor")
    st.subheader("Welcome to the Career Intelligence System")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Total Students", f"{len(df):,}")

    with c2:
        st.metric("Total Features", len(df.columns))

    with c3:
        st.metric(
            "Career Categories",
            df["Target_Career"].nunique()
        )

    st.divider()

    st.header("About the Project")

    st.write(
        "This system analyzes student skills, identifies skill gaps, "
        "evaluates career readiness and helps predict suitable career paths."
    )

    st.info(
        "Use the navigation menu on the left to explore different modules."
    )

elif page == "📊 Data Analysis":
    st.title("📊 Data Analysis")
    st.write("This section will contain detailed statistical and graphical analysis.")

    st.subheader("Dataset Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Rows", f"{len(df):,}")

    with c2:
        st.metric("Columns", len(df.columns))

    with c3:
        st.metric("Missing Values", int(df.isnull().sum().sum()))

    with c4:
        st.metric("Duplicate Rows", int(df.duplicated().sum()))

    st.subheader("Data Preview")

    st.dataframe(df.head(20), use_container_width=True)

elif page == "🧠 Skill Gap Analysis":
    st.title("🧠 Skill Gap Analysis")

    st.write(
        "This module will identify strong skills, weak skills "
        "and career-wise skill gaps."
    )

    st.metric(
        "Average Skill Gap Score",
        round(df["Skill_Gap_Score"].mean(), 2)
    )

elif page == "🎯 Career Predictor":
    st.title("🎯 Career Predictor")

    st.write(
        "Enter student information to predict a suitable career."
    )

    st.info(
        "Career prediction module will be added here."
    )

elif page == "👨‍🎓 Student Analysis":
    st.title("👨‍🎓 Student Analysis")

    st.write(
        "Search and analyze individual student information."
    )

    if "Student_ID" in df.columns:
        student_id = st.text_input("Enter Student ID")

        if student_id:
            result = df[
                df["Student_ID"].astype(str) == student_id
            ]

            if len(result) > 0:
                st.success("Student found!")
                st.dataframe(
                    result,
                    use_container_width=True
                )
            else:
                st.warning("Student ID not found.")

elif page == "📈 Career Insights":
    st.title("📈 Career Insights")

    st.write(
        "This section will contain career-wise comparisons, "
        "top skills and career readiness insights."
    )

    career_count = df["Target_Career"].value_counts()

    st.subheader("Students by Career")

    st.bar_chart(career_count)

elif page == "📁 Dataset":
    st.title("📁 Complete Dataset")

    st.write(
        f"Total Records: {len(df):,}"
    )

    st.dataframe(
        df,
        use_container_width=True,
        height=600
    )

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Dataset",
        csv_data,
        "ai_project.csv",
        "text/csv"
    )

    st.header("Q2. How many missing values are present in the dataset?")

missing_values = df.isnull().sum().sum()

st.metric(
    "Total Missing Values",
    missing_values
)

if missing_values == 0:
    st.success("There are no missing values in the dataset.")
else:
    st.warning("The dataset contains missing values.")

missing_by_column = df.isnull().sum()

st.dataframe(
    missing_by_column[missing_by_column > 0].to_frame("Missing Values"),
    use_container_width=True
)

st.header("Q3. Which Target Career has the highest number of students?")

career_counts = df["Target_Career"].value_counts()

top_career = career_counts.index[0]
top_count = career_counts.iloc[0]

st.subheader("Result")

st.metric("Most Popular Target Career", top_career)

st.metric("Number of Students", f"{top_count:,}")

st.subheader("Career-wise Student Count")

result = career_counts.reset_index()

result.columns = [
    "Target Career",
    "Number of Students"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q4. What is the average CGPA of students in each Target Career?")

career_cgpa = df.groupby(
    "Target_Career"
)["CGPA"].mean().sort_values(ascending=False)

highest_career = career_cgpa.index[0]
highest_cgpa = career_cgpa.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Average CGPA",
    highest_career
)

st.metric(
    "Highest Average CGPA",
    f"{highest_cgpa:.2f}"
)

st.subheader("Average CGPA by Target Career")

result = career_cgpa.reset_index()

result.columns = [
    "Target Career",
    "Average CGPA"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q5. What is the average Career Readiness Score of all students?")

average_readiness = df["Career_Readiness_Score"].mean()

st.subheader("Result")

st.metric(
    "Average Career Readiness Score",
    f"{average_readiness:.2f}"
)

st.write(
    f"The average Career Readiness Score of all students is {average_readiness:.2f}."
)

st.header("Q6. Which Target Career has the highest average Career Readiness Score?")

career_readiness = df.groupby(
    "Target_Career"
)["Career_Readiness_Score"].mean().sort_values(ascending=False)

highest_career = career_readiness.index[0]
highest_score = career_readiness.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Average Readiness",
    highest_career
)

st.metric(
    "Highest Average Career Readiness Score",
    f"{highest_score:.2f}"
)

st.subheader("Average Career Readiness Score by Target Career")

result = career_readiness.reset_index()

result.columns = [
    "Target Career",
    "Average Career Readiness Score"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q7. Which Target Career has the highest average Skill Gap Score?")

career_skill_gap = df.groupby(
    "Target_Career"
)["Skill_Gap_Score"].mean().sort_values(ascending=False)

highest_gap_career = career_skill_gap.index[0]
highest_gap_score = career_skill_gap.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Average Skill Gap",
    highest_gap_career
)

st.metric(
    "Highest Average Skill Gap Score",
    f"{highest_gap_score:.2f}"
)

st.subheader("Average Skill Gap Score by Target Career")

result = career_skill_gap.reset_index()

result.columns = [
    "Target Career",
    "Average Skill Gap Score"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q8. What is the distribution of students across different Readiness Levels?")

readiness_counts = df["Readiness_Level"].value_counts()

st.subheader("Result")

st.dataframe(
    readiness_counts.rename("Number of Students"),
    use_container_width=True
)

st.subheader("Readiness Level Distribution")

st.bar_chart(readiness_counts)

st.header("Q9. Which skill has the highest average score among all students?")

skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Communication",
    "Problem_Solving",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in skills
    if skill in df.columns
]

skill_average = df[available_skills].mean().sort_values(
    ascending=False
)

highest_skill = skill_average.index[0]
highest_score = skill_average.iloc[0]

st.subheader("Result")

st.metric(
    "Highest Average Skill",
    highest_skill
)

st.metric(
    "Highest Average Skill Score",
    f"{highest_score:.2f}"
)

st.subheader("Average Score of All Skills")

result = skill_average.reset_index()

result.columns = [
    "Skill",
    "Average Score"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q10. Which skill has the lowest average score among all students?")

skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Communication",
    "Problem_Solving",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in skills
    if skill in df.columns
]

skill_average = df[available_skills].mean().sort_values()

lowest_skill = skill_average.index[0]
lowest_score = skill_average.iloc[0]

st.subheader("Result")

st.metric(
    "Lowest Average Skill",
    lowest_skill
)

st.metric(
    "Lowest Average Skill Score",
    f"{lowest_score:.2f}"
)

st.subheader("Average Score of All Skills")

result = skill_average.reset_index()

result.columns = [
    "Skill",
    "Average Score"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q11. What are the Top 10 Skills based on average student scores?")

skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Communication",
    "Problem_Solving",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in skills
    if skill in df.columns
]

skill_average = df[available_skills].mean().sort_values(
    ascending=False
)

top_10_skills = skill_average.head(10)

st.subheader("Result")

st.dataframe(
    top_10_skills.rename("Average Score"),
    use_container_width=True
)

st.subheader("Top 10 Skills")

st.bar_chart(top_10_skills)
st.header("Q12. What are the Bottom 10 Skills based on average student scores?")

skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Communication",
    "Problem_Solving",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in skills
    if skill in df.columns
]

skill_average = df[available_skills].mean().sort_values()

bottom_10_skills = skill_average.head(10)

st.subheader("Result")

st.dataframe(
    bottom_10_skills.rename("Average Score"),
    use_container_width=True
)

st.subheader("Bottom 10 Skills")

st.bar_chart(bottom_10_skills)
st.header("Q13. How does the number of projects affect Career Readiness?")

project_readiness = df.groupby(
    "Projects_Count"
)["Career_Readiness_Score"].mean().sort_index()

st.subheader("Result")

st.dataframe(
    project_readiness.rename("Average Career Readiness Score"),
    use_container_width=True
)

st.subheader("Projects vs Career Readiness")

st.line_chart(project_readiness)
st.header("Q14. How does internship duration affect Career Readiness?")

internship_readiness = df.groupby(
    "Internship_Months"
)["Career_Readiness_Score"].mean().sort_index()

st.subheader("Result")

st.dataframe(
    internship_readiness.rename("Average Career Readiness Score"),
    use_container_width=True
)

st.subheader("Internship Duration vs Career Readiness")

st.line_chart(internship_readiness)
st.header("Q15. How does the number of certifications affect Career Readiness?")

certification_readiness = df.groupby(
    "Certifications"
)["Career_Readiness_Score"].mean().sort_index()

st.subheader("Result")

st.dataframe(
    certification_readiness.rename("Average Career Readiness Score"),
    use_container_width=True
)

st.subheader("Certifications vs Career Readiness")

st.line_chart(certification_readiness)
st.header("Q16. How does work experience affect Career Readiness?")

experience_readiness = df.groupby(
    "Experience_Years"
)["Career_Readiness_Score"].mean().sort_index()

st.subheader("Result")

st.dataframe(
    experience_readiness.rename("Average Career Readiness Score"),
    use_container_width=True
)

st.subheader("Work Experience vs Career Readiness")

st.line_chart(experience_readiness)
st.header("Q17. What is the average Career Readiness Score for each gender?")

gender_readiness = df.groupby(
    "Gender"
)["Career_Readiness_Score"].mean().sort_values(ascending=False)

st.subheader("Result")

st.dataframe(
    gender_readiness.rename("Average Career Readiness Score"),
    use_container_width=True
)

st.subheader("Gender vs Career Readiness")

st.bar_chart(gender_readiness)
st.header("Q18. Which specialization has the highest number of students?")

specialization_counts = df["Specialization"].value_counts()

top_specialization = specialization_counts.index[0]
top_count = specialization_counts.iloc[0]

st.subheader("Result")

st.metric(
    "Most Popular Specialization",
    top_specialization
)

st.metric(
    "Number of Students",
    f"{top_count:,}"
)

st.subheader("Students by Specialization")

result = specialization_counts.reset_index()

result.columns = [
    "Specialization",
    "Number of Students"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q19. What is the average CGPA for each education level?")

education_cgpa = df.groupby(
    "Education"
)["CGPA"].mean().sort_values(ascending=False)

highest_education = education_cgpa.index[0]
highest_cgpa = education_cgpa.iloc[0]

st.subheader("Result")

st.metric(
    "Education Level with Highest Average CGPA",
    highest_education
)

st.metric(
    "Highest Average CGPA",
    f"{highest_cgpa:.2f}"
)

st.subheader("Average CGPA by Education Level")

result = education_cgpa.reset_index()

result.columns = [
    "Education Level",
    "Average CGPA"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q20. What is the relationship between Interview Score and Career Readiness?")

interview_readiness = df.groupby(
    "Interview_Score"
)["Career_Readiness_Score"].mean().sort_index()

st.subheader("Result")

st.dataframe(
    interview_readiness.rename("Average Career Readiness Score"),
    use_container_width=True
)

st.subheader("Interview Score vs Career Readiness")

st.line_chart(interview_readiness)
st.header("Q21. What is the relationship between Resume Score and Career Readiness?")

resume_readiness = df.groupby(
    "Resume_Score"
)["Career_Readiness_Score"].mean().sort_index()

st.subheader("Result")

st.dataframe(
    resume_readiness.rename("Average Career Readiness Score"),
    use_container_width=True
)

st.subheader("Resume Score vs Career Readiness")

st.line_chart(resume_readiness)
st.header("Q22. What is the relationship between Aptitude Score and Career Readiness?")

aptitude_readiness = df.groupby(
    "Aptitude_Score"
)["Career_Readiness_Score"].mean().sort_index()

st.subheader("Result")

st.dataframe(
    aptitude_readiness.rename("Average Career Readiness Score"),
    use_container_width=True
)

st.subheader("Aptitude Score vs Career Readiness")

st.line_chart(aptitude_readiness)
st.header("Q23. What is the relationship between Soft Skills Score and Career Readiness?")

soft_skill_readiness = df.groupby(
    "Soft_Skills_Score"
)["Career_Readiness_Score"].mean().sort_index()

st.subheader("Result")

st.dataframe(
    soft_skill_readiness.rename("Average Career Readiness Score"),
    use_container_width=True
)

st.subheader("Soft Skills Score vs Career Readiness")

st.line_chart(soft_skill_readiness)
st.header("Q24. What is the relationship between Python Skill and Machine Learning Skill?")

python_ml = df.groupby(
    "Python"
)["Machine_Learning"].mean().sort_index()

st.subheader("Result")

st.dataframe(
    python_ml.rename("Average Machine Learning Score"),
    use_container_width=True
)

st.subheader("Python Skill vs Machine Learning Skill")

st.line_chart(python_ml)
st.header("Q25. What is the average Career Readiness Score for each Readiness Level?")

readiness_score = df.groupby(
    "Readiness_Level"
)["Career_Readiness_Score"].mean().sort_values(ascending=False)

st.subheader("Result")

st.dataframe(
    readiness_score.rename("Average Career Readiness Score"),
    use_container_width=True
)

st.subheader("Readiness Level vs Career Readiness Score")

st.bar_chart(readiness_score)
st.header("Q26. Which Target Career has the highest average Project Count?")

career_projects = df.groupby(
    "Target_Career"
)["Projects_Count"].mean().sort_values(ascending=False)

highest_career = career_projects.index[0]
highest_project_count = career_projects.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Average Project Count",
    highest_career
)

st.metric(
    "Highest Average Project Count",
    f"{highest_project_count:.2f}"
)

st.subheader("Average Project Count by Target Career")

result = career_projects.reset_index()

result.columns = [
    "Target Career",
    "Average Project Count"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q27. Which Target Career has the highest average number of certifications?")

career_certifications = df.groupby(
    "Target_Career"
)["Certifications"].mean().sort_values(ascending=False)

highest_career = career_certifications.index[0]
highest_certifications = career_certifications.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Average Certifications",
    highest_career
)

st.metric(
    "Highest Average Certifications",
    f"{highest_certifications:.2f}"
)

st.subheader("Average Certifications by Target Career")

result = career_certifications.reset_index()

result.columns = [
    "Target Career",
    "Average Certifications"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q28. Which Target Career has the highest average Internship Duration?")

career_internship = df.groupby(
    "Target_Career"
)["Internship_Months"].mean().sort_values(ascending=False)

highest_career = career_internship.index[0]
highest_internship = career_internship.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Average Internship Duration",
    highest_career
)

st.metric(
    "Highest Average Internship Duration",
    f"{highest_internship:.2f} months"
)

st.subheader("Average Internship Duration by Target Career")

result = career_internship.reset_index()

result.columns = [
    "Target Career",
    "Average Internship Duration"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q29. Which Target Career has the highest average Work Experience?")

career_experience = df.groupby(
    "Target_Career"
)["Experience_Years"].mean().sort_values(ascending=False)

highest_career = career_experience.index[0]
highest_experience = career_experience.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Average Work Experience",
    highest_career
)

st.metric(
    "Highest Average Work Experience",
    f"{highest_experience:.2f} years"
)

st.subheader("Average Work Experience by Target Career")

result = career_experience.reset_index()

result.columns = [
    "Target Career",
    "Average Work Experience"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q30. Which Target Career has the highest average Aptitude Score?")

career_aptitude = df.groupby(
    "Target_Career"
)["Aptitude_Score"].mean().sort_values(ascending=False)

highest_career = career_aptitude.index[0]
highest_aptitude = career_aptitude.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Average Aptitude Score",
    highest_career
)

st.metric(
    "Highest Average Aptitude Score",
    f"{highest_aptitude:.2f}"
)

st.subheader("Average Aptitude Score by Target Career")

result = career_aptitude.reset_index()

result.columns = [
    "Target Career",
    "Average Aptitude Score"
]

st.dataframe(
    result,
    use_container_width=True
)
st.header("Q31. Which technical skill has the largest skill gap among students?")

technical_skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in technical_skills
    if skill in df.columns
]

skill_gap = 10 - df[available_skills].mean()
skill_gap = skill_gap.sort_values(ascending=False)

largest_gap_skill = skill_gap.index[0]
largest_gap = skill_gap.iloc[0]

st.subheader("Result")

st.metric(
    "Skill with Largest Gap",
    largest_gap_skill
)

st.metric(
    "Largest Average Skill Gap",
    f"{largest_gap:.2f}"
)

st.subheader("Technical Skill Gap")

result = skill_gap.reset_index()

result.columns = [
    "Technical Skill",
    "Average Skill Gap"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(skill_gap)
st.header("Q32. Which soft skill has the largest skill gap among students?")

soft_skills = [
    "Communication",
    "Problem_Solving"
]

available_skills = [
    skill for skill in soft_skills
    if skill in df.columns
]

soft_skill_gap = 10 - df[available_skills].mean()
soft_skill_gap = soft_skill_gap.sort_values(ascending=False)

largest_gap_skill = soft_skill_gap.index[0]
largest_gap = soft_skill_gap.iloc[0]

st.subheader("Result")

st.metric(
    "Soft Skill with Largest Gap",
    largest_gap_skill
)

st.metric(
    "Largest Average Soft Skill Gap",
    f"{largest_gap:.2f}"
)

st.subheader("Soft Skill Gap")

result = soft_skill_gap.reset_index()

result.columns = [
    "Soft Skill",
    "Average Skill Gap"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(soft_skill_gap)
st.header("Q33. Which Target Career has the highest overall skill gap?")

technical_skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in technical_skills
    if skill in df.columns
]

career_skill_gap = df.groupby(
    "Target_Career"
)[available_skills].mean()

career_skill_gap = 10 - career_skill_gap

overall_gap = career_skill_gap.mean(axis=1).sort_values(
    ascending=False
)

highest_gap_career = overall_gap.index[0]
highest_gap = overall_gap.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Overall Skill Gap",
    highest_gap_career
)

st.metric(
    "Highest Average Skill Gap",
    f"{highest_gap:.2f}"
)

st.subheader("Overall Skill Gap by Target Career")

result = overall_gap.reset_index()

result.columns = [
    "Target Career",
    "Average Skill Gap"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(overall_gap)
st.header("Q34. Which Target Career has the lowest overall skill gap?")

technical_skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in technical_skills
    if skill in df.columns
]

career_skill_gap = df.groupby(
    "Target_Career"
)[available_skills].mean()

career_skill_gap = 10 - career_skill_gap

overall_gap = career_skill_gap.mean(axis=1).sort_values()

lowest_gap_career = overall_gap.index[0]
lowest_gap = overall_gap.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Lowest Overall Skill Gap",
    lowest_gap_career
)

st.metric(
    "Lowest Average Skill Gap",
    f"{lowest_gap:.2f}"
)

st.subheader("Overall Skill Gap by Target Career")

result = overall_gap.reset_index()

result.columns = [
    "Target Career",
    "Average Skill Gap"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(overall_gap)
st.header("Q35. Which Target Career requires the highest Python proficiency?")

career_python = df.groupby(
    "Target_Career"
)["Python"].mean().sort_values(ascending=False)

highest_career = career_python.index[0]
highest_python_score = career_python.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Python Requirement",
    highest_career
)

st.metric(
    "Highest Average Python Score",
    f"{highest_python_score:.2f}"
)

st.subheader("Average Python Score by Target Career")

result = career_python.reset_index()

result.columns = [
    "Target Career",
    "Average Python Score"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(career_python)
st.header("Q36. Which Target Career requires the highest Machine Learning proficiency?")

career_ml = df.groupby(
    "Target_Career"
)["Machine_Learning"].mean().sort_values(ascending=False)

highest_career = career_ml.index[0]
highest_ml_score = career_ml.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Machine Learning Requirement",
    highest_career
)

st.metric(
    "Highest Average Machine Learning Score",
    f"{highest_ml_score:.2f}"
)

st.subheader("Average Machine Learning Score by Target Career")

result = career_ml.reset_index()

result.columns = [
    "Target Career",
    "Average Machine Learning Score"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(career_ml)
st.header("Q37. Which Target Career requires the highest SQL proficiency?")

career_sql = df.groupby(
    "Target_Career"
)["SQL"].mean().sort_values(ascending=False)

highest_career = career_sql.index[0]
highest_sql_score = career_sql.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest SQL Requirement",
    highest_career
)

st.metric(
    "Highest Average SQL Score",
    f"{highest_sql_score:.2f}"
)

st.subheader("Average SQL Score by Target Career")

result = career_sql.reset_index()

result.columns = [
    "Target Career",
    "Average SQL Score"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(career_sql)
st.header("Q38. Which Target Career requires the highest Data Analysis proficiency?")

career_data_analysis = df.groupby(
    "Target_Career"
)["Data_Analysis"].mean().sort_values(ascending=False)

highest_career = career_data_analysis.index[0]
highest_score = career_data_analysis.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Data Analysis Requirement",
    highest_career
)

st.metric(
    "Highest Average Data Analysis Score",
    f"{highest_score:.2f}"
)

st.subheader("Average Data Analysis Score by Target Career")

result = career_data_analysis.reset_index()

result.columns = [
    "Target Career",
    "Average Data Analysis Score"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(career_data_analysis)
st.header("Q39. Which Target Career requires the highest Communication skill?")

career_communication = df.groupby(
    "Target_Career"
)["Communication"].mean().sort_values(ascending=False)

highest_career = career_communication.index[0]
highest_score = career_communication.iloc[0]

st.subheader("Result")

st.metric(
    "Career with Highest Communication Requirement",
    highest_career
)

st.metric(
    "Highest Average Communication Score",
    f"{highest_score:.2f}"
)

st.subheader("Average Communication Score by Target Career")

result = career_communication.reset_index()

result.columns = [
    "Target Career",
    "Average Communication Score"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(career_communication)
st.header("Q40. Which students are highly career-ready but have significant skill gaps?")

technical_skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in technical_skills
    if skill in df.columns
]

df["Average_Technical_Skill"] = df[available_skills].mean(axis=1)

df["Calculated_Skill_Gap"] = (
    10 - df["Average_Technical_Skill"]
)

high_ready_high_gap = df[
    (df["Career_Readiness_Score"] >= 7) &
    (df["Calculated_Skill_Gap"] >= 3)
].copy()

st.subheader("Result")

st.metric(
    "Highly Career-Ready Students with Significant Skill Gap",
    f"{len(high_ready_high_gap):,}"
)

st.subheader("Student Details")

columns_to_show = [
    "Career_Readiness_Score",
    "Calculated_Skill_Gap",
    "Target_Career",
    "CGPA"
]

available_columns = [
    col for col in columns_to_show
    if col in high_ready_high_gap.columns
]

st.dataframe(
    high_ready_high_gap[available_columns].head(100),
    use_container_width=True
)
st.header("Q41. Which students have strong technical skills but low career readiness?")

technical_skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in technical_skills
    if skill in df.columns
]

df["Average_Technical_Skill"] = df[available_skills].mean(axis=1)

strong_technical_low_ready = df[
    (df["Average_Technical_Skill"] >= 7) &
    (df["Career_Readiness_Score"] < 5)
].copy()

st.subheader("Result")

st.metric(
    "Students with Strong Technical Skills but Low Career Readiness",
    f"{len(strong_technical_low_ready):,}"
)

st.subheader("Student Details")

columns_to_show = [
    "CGPA",
    "Average_Technical_Skill",
    "Career_Readiness_Score",
    "Target_Career"
]

available_columns = [
    col for col in columns_to_show
    if col in strong_technical_low_ready.columns
]

st.dataframe(
    strong_technical_low_ready[available_columns].head(100),
    use_container_width=True
)
st.header("Q42. Which students have low technical skills and low career readiness?")

technical_skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in technical_skills
    if skill in df.columns
]

df["Average_Technical_Skill"] = df[available_skills].mean(axis=1)

low_skill_low_ready = df[
    (df["Average_Technical_Skill"] < 5) &
    (df["Career_Readiness_Score"] < 5)
].copy()

st.subheader("Result")

st.metric(
    "Students with Low Technical Skills and Low Career Readiness",
    f"{len(low_skill_low_ready):,}"
)

st.subheader("Student Details")

columns_to_show = [
    "CGPA",
    "Average_Technical_Skill",
    "Career_Readiness_Score",
    "Target_Career"
]

available_columns = [
    col for col in columns_to_show
    if col in low_skill_low_ready.columns
]

st.dataframe(
    low_skill_low_ready[available_columns].head(100),
    use_container_width=True
)
st.header("Q43. What are the top 5 skills students should improve for their selected career?")

technical_skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in technical_skills
    if skill in df.columns
]

skill_gaps = 10 - df[available_skills].mean()

top_5_gaps = skill_gaps.sort_values(
    ascending=False
).head(5)

st.subheader("Result")

st.dataframe(
    top_5_gaps.rename("Average Skill Gap"),
    use_container_width=True
)

st.subheader("Top 5 Skills to Improve")

st.bar_chart(top_5_gaps)
st.header("Q44. What is the average number of missing skills for each Target Career?")

technical_skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in technical_skills
    if skill in df.columns
]

df["Missing_Skills_Count"] = (
    (df[available_skills] < 5).sum(axis=1)
)

career_missing_skills = df.groupby(
    "Target_Career"
)["Missing_Skills_Count"].mean().sort_values(
    ascending=False
)

st.subheader("Result")

result = career_missing_skills.reset_index()

result.columns = [
    "Target Career",
    "Average Number of Missing Skills"
]

st.dataframe(
    result,
    use_container_width=True
)

st.subheader("Average Missing Skills by Target Career")

st.bar_chart(career_missing_skills)
st.header("Q45. Which career direction is most suitable for students with high Python and Machine Learning scores?")

career_scores = df.groupby("Target_Career")[
    ["Python", "Machine_Learning"]
].mean()

career_scores["Combined_Score"] = (
    career_scores["Python"] +
    career_scores["Machine_Learning"]
) / 2

career_scores = career_scores.sort_values(
    "Combined_Score",
    ascending=False
)

best_career = career_scores.index[0]
best_score = career_scores["Combined_Score"].iloc[0]

st.subheader("Result")

st.metric(
    "Most Suitable Career Direction",
    best_career
)

st.metric(
    "Combined Python + Machine Learning Score",
    f"{best_score:.2f}"
)

st.subheader("Career-wise Python and Machine Learning Scores")

result = career_scores.reset_index()

result.columns = [
    "Target Career",
    "Average Python Score",
    "Average Machine Learning Score",
    "Combined Score"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(
    career_scores["Combined_Score"]
)
st.header("Q46. Which career direction is most suitable for students with high SQL and Data Analysis scores?")

career_scores = df.groupby("Target_Career")[
    ["SQL", "Data_Analysis"]
].mean()

career_scores["Combined_Score"] = (
    career_scores["SQL"] +
    career_scores["Data_Analysis"]
) / 2

career_scores = career_scores.sort_values(
    "Combined_Score",
    ascending=False
)

best_career = career_scores.index[0]
best_score = career_scores["Combined_Score"].iloc[0]

st.subheader("Result")

st.metric(
    "Most Suitable Career Direction",
    best_career
)

st.metric(
    "Combined SQL + Data Analysis Score",
    f"{best_score:.2f}"
)

st.subheader("Career-wise SQL and Data Analysis Scores")

result = career_scores.reset_index()

result.columns = [
    "Target Career",
    "Average SQL Score",
    "Average Data Analysis Score",
    "Combined Score"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(
    career_scores["Combined_Score"]
)
st.header("Q47. Which career direction is most suitable for students with strong Communication and Problem-Solving skills?")

career_scores = df.groupby("Target_Career")[
    ["Communication", "Problem_Solving"]
].mean()

career_scores["Combined_Score"] = (
    career_scores["Communication"] +
    career_scores["Problem_Solving"]
) / 2

career_scores = career_scores.sort_values(
    "Combined_Score",
    ascending=False
)

best_career = career_scores.index[0]
best_score = career_scores["Combined_Score"].iloc[0]

st.subheader("Result")

st.metric(
    "Most Suitable Career Direction",
    best_career
)

st.metric(
    "Combined Communication + Problem-Solving Score",
    f"{best_score:.2f}"
)

st.subheader("Career-wise Communication and Problem-Solving Scores")

result = career_scores.reset_index()

result.columns = [
    "Target Career",
    "Average Communication Score",
    "Average Problem-Solving Score",
    "Combined Score"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(
    career_scores["Combined_Score"]
)
st.header("Q48. How many students are ready for their selected career?")

technical_skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in technical_skills
    if skill in df.columns
]

df["Average_Technical_Skill"] = df[available_skills].mean(axis=1)

ready_students = df[
    (df["Average_Technical_Skill"] >= 7) &
    (df["Career_Readiness_Score"] >= 7)
].copy()

ready_count = len(ready_students)
total_students = len(df)

ready_percentage = (
    ready_count / total_students
) * 100

st.subheader("Result")

st.metric(
    "Career-Ready Students",
    f"{ready_count:,}"
)

st.metric(
    "Percentage of Career-Ready Students",
    f"{ready_percentage:.2f}%"
)

st.subheader("Career-Ready Student Details")

columns_to_show = [
    "CGPA",
    "Average_Technical_Skill",
    "Career_Readiness_Score",
    "Target_Career"
]

available_columns = [
    col for col in columns_to_show
    if col in ready_students.columns
]

st.dataframe(
    ready_students[available_columns].head(100),
    use_container_width=True
)
st.header("Q49. How many students should consider changing their selected career?")

technical_skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in technical_skills
    if skill in df.columns
]

df["Average_Technical_Skill"] = df[available_skills].mean(axis=1)

df["Skill_Gap"] = 10 - df["Average_Technical_Skill"]

career_change_students = df[
    (df["Skill_Gap"] >= 4) &
    (df["Career_Readiness_Score"] < 5)
].copy()

change_count = len(career_change_students)
total_students = len(df)

change_percentage = (
    change_count / total_students
) * 100

st.subheader("Result")

st.metric(
    "Students Who Should Consider a Different Career Direction",
    f"{change_count:,}"
)

st.metric(
    "Percentage of Students",
    f"{change_percentage:.2f}%"
)

st.subheader("Students Requiring Career Direction Review")

columns_to_show = [
    "CGPA",
    "Average_Technical_Skill",
    "Skill_Gap",
    "Career_Readiness_Score",
    "Target_Career"
]

available_columns = [
    col for col in columns_to_show
    if col in career_change_students.columns
]

st.dataframe(
    career_change_students[available_columns].head(100),
    use_container_width=True
)
st.header("Q50. AI Career Recommendation System")

st.write(
    "Select a student to get a career recommendation based on "
    "skills, academic performance, experience and career readiness."
)

student_index = st.number_input(
    "Enter Student Row Number",
    min_value=0,
    max_value=len(df) - 1,
    value=0,
    step=1
)

student = df.iloc[student_index]

technical_skills = [
    "Python",
    "Java",
    "SQL",
    "Machine_Learning",
    "Data_Analysis",
    "Statistics",
    "Excel",
    "PowerBI",
    "Cloud_Computing",
    "Cybersecurity",
    "Web_Development",
    "Git",
    "Linux",
    "Database_Management"
]

available_skills = [
    skill for skill in technical_skills
    if skill in df.columns
]

# Calculate student's average skill score
student_skill_score = student[available_skills].mean()

# Career-wise skill averages
career_profiles = df.groupby(
    "Target_Career"
)[available_skills].mean()

# Calculate similarity between student's skills and each career profile
career_difference = (
    career_profiles - student[available_skills]
).abs().mean(axis=1)

# Give bonus for overall career readiness
career_readiness = student["Career_Readiness_Score"]

recommendation_score = (
    10 - career_difference
) + (career_readiness / 10)

recommendation_score = recommendation_score.sort_values(
    ascending=False
)

recommended_career = recommendation_score.index[0]
best_score = recommendation_score.iloc[0]

st.subheader("Career Recommendation")

st.metric(
    "Recommended Career",
    recommended_career
)

st.metric(
    "Recommendation Score",
    f"{best_score:.2f}"
)

st.subheader("Student Profile")

profile = {
    "CGPA": student["CGPA"],
    "Average Technical Skill": student_skill_score,
    "Career Readiness Score": student["Career_Readiness_Score"],
    "Target Career": student["Target_Career"]
}

st.dataframe(
    pd.DataFrame([profile]),
    use_container_width=True
)

st.subheader("Career Recommendation Ranking")

result = recommendation_score.reset_index()

result.columns = [
    "Career",
    "Recommendation Score"
]

st.dataframe(
    result,
    use_container_width=True
)

st.bar_chart(recommendation_score)