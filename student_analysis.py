import numpy as np 
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt 
import streamlit as st

# Data loading and Handling 
Dataset = pd.read_csv("School_Student_Dataset.csv")

Dataset["attendance_percentage"] = Dataset["attendance_percentage"].fillna(Dataset["attendance_percentage"].mean())
Dataset["study_hours"] = Dataset["study_hours"].fillna(Dataset["study_hours"].mean())
Dataset["internal_assignment_marks"] = Dataset["internal_assignment_marks"].fillna(Dataset["internal_assignment_marks"].mean())
Dataset["previous_exam_score"] = Dataset["previous_exam_score"].fillna(Dataset["previous_exam_score"].mean())
Dataset["section"] = Dataset["section"].fillna(Dataset["section"].mode()[0])
Dataset["gender"] = Dataset["gender"].fillna(Dataset["gender"].mode()[0])
Dataset["final_exam_marks"] = Dataset["final_exam_marks"].fillna(Dataset["final_exam_marks"].mean())

Section_Avg_Score = Dataset.groupby("section")["final_exam_marks"].mean()
Avg_Section_Attend = Dataset.groupby("section")["attendance_percentage"].mean()

Top_score = Dataset["final_exam_marks"].max()
Top_name = Dataset[Dataset["final_exam_marks"]==Top_score]["student_name"]
Top_section = Dataset[Dataset["final_exam_marks"]==Top_score]["section"]

Low_score = Dataset["final_exam_marks"].min()
Low_name = Dataset[Dataset["final_exam_marks"]==Low_score]["student_name"]
Low_section = Dataset[Dataset["final_exam_marks"]==Low_score]["section"]

Top_name = Top_name.head(2)
Top_2 = Top_name.to_list()
Top_section = Top_section.head(2)
Top_2_section = Top_section.to_list()
Low_name = Low_name.head(2)
Low_2 = Low_name.to_list()
Low_section = Low_section.head(2)
Low_2_section = Low_section.to_list()

print(f"Low Score --> {Low_score}")
print(f"Low_name --> {Low_name}")
print(f"Top Score --> {Top_score}")
print(f"Top score --> {Top_name}")
print(Top_2)


# Count Plot
fig1, ax1 = plt.subplots(figsize=(5,5))
ax1 =sns.countplot(x=Dataset["section"],hue=Dataset["gender"],data=Dataset)
ax1.bar_label(ax1.containers[0])
ax1.bar_label(ax1.containers[1])

# Scatter Plot
fig2, ax2 = plt.subplots(figsize=(5,5))
ax2 = sns.scatterplot(x=Dataset["study_hours"],y=Dataset["final_exam_marks"],data=Dataset)
ax2.set_xlabel("Study Hours")
ax2.set_ylabel("Final Exam Score")
ax2.set_title("Study Hour VS Final Exam Score")

#Final Exam Marks Distribution
fig3, ax3 = plt.subplots(figsize=(5,5))
ax2 = sns.histplot(Dataset["final_exam_marks"],kde=True)
ax3.set_label("Final Exam Makrs Distribution")

#scatter plot
fig4, ax4 = plt.subplots(figsize=(5,5))
ax4 = sns.scatterplot(x=Dataset["attendance_percentage"],y=Dataset["final_exam_marks"],data=Dataset)
ax4.set_xlabel("Attendnace Percentage")
ax4.set_ylabel("Final Exam Marks")
ax4.set_label("Attendance Percentage VS Final Exam Marks")

#Scatter Plot
fig5, ax5 = plt.subplots(figsize=(5,5))
ax5 = sns.scatterplot(x=Dataset["previous_exam_score"],y=Dataset["final_exam_marks"],data=Dataset)
ax5.set_xlabel("Previous Exam Marks")
ax5.set_ylabel("Final Exam Marks")
ax5.set_label("Previous VS Final Exam Score")


# Bar Chart
fig6, ax6 = plt.subplots(figsize=(5,5))
ax6 = sns.barplot(x=Dataset["gender"],y=Dataset["final_exam_marks"],data=Dataset,hue=Dataset["section"])
ax6.set_xlabel("Section and gender")
ax6.set_ylabel("Final Exam Score")

#Box plot
fig7, ax7 = plt.subplots(figsize=(5,5))
ax7 = sns.violinplot(x=Dataset["section"],y=Dataset["final_exam_marks"],data=Dataset)
ax7.set_xlabel("Section's")
ax7.set_ylabel("Final Exam Score")

# Heat Map
fig8, ax8 = plt.subplots(figsize=(5,5))
heatmap_data = Dataset.pivot_table(
    values="final_exam_marks",
    index="section",
    columns="study_hours",
    aggfunc="mean"
)

sns.heatmap(heatmap_data, cmap="coolwarm", annot=True)
ax8.set_title("Average Marks by Section and Study Hours")

# Bubble plot
fig9, ax9 = plt.subplots(figsize=(5,5))
ax9 = sns.scatterplot(x=Dataset["study_hours"],y=Dataset["final_exam_marks"],s=Dataset["attendance_percentage"],sizes=(20,100),alpha=0.5,c=Dataset["attendance_percentage"],cmap="Wistia")
ax9.set_xlabel("Study Hours")
ax9.set_ylabel("Final Exam Marks")
ax9.set_title("Bubble Chart: Study Hours vs Final Exam Marks (Size = Attendance)")


fig10, ax10 = plt.subplots(figsize=(5,5))
ax10 = sns.ecdfplot(data=Dataset,x=Dataset["final_exam_marks"],hue=Dataset["section"])
ax10.set_xlabel("Final Exam Marks")
ax10.set_ylabel("Cumulative student of proportion")
ax10.set_title("CDF Of Final Exam Marks")

# DashBoard 
st.set_page_config(page_title="Student Analytics Dashboard", page_icon="📊", layout="wide")

col1,col2,col3 = st.columns(3)

with col1:
    st.success(f"{Top_2[0]} \n being the topper of class from section \n {Top_2_section[0]} \n and has score {Top_score}")
with col2:
    st.success(f"{Top_2[1]} \n being the second runner up from section \n {Top_2_section[1]} \n has score {Top_score}")
with col3:
    st.warning(f"{Low_2[0]} \n has score the lowest marks from section \n {Low_2_section[0]} \n and score {Low_score}")

col4,col5,col6 = st.columns(3)
with col4:
    st.info(f"Average Attendnace From Each Section is {Avg_Section_Attend}")

with col5:
    pass
with col6:
    st.info(f"Average Marks from each section is {Section_Avg_Score}")

col7,col8 = st.columns(2)

with col7:
    st.write("Gender Distribution Section Vise")
    st.pyplot(fig1)

with col8:
    st.write("Affect of Study Hours on Students Marks")
    st.pyplot(fig2)

col9,col10 = st.columns(2)
with col9:
    st.write("FInal Exam Marks Distribution")
    st.pyplot(fig3)
with col10:
    st.write("Attendance Percentage VS Final Exam Marks")
    st.pyplot(fig4)

col11,col12 = st.columns(2)
with col11:
    st.write("Previous Exam Marks VS Final Exam Marks")
    st.pyplot(fig5)

with col12:
    st.write("Section and their Final Exam Marks")
    st.pyplot(fig6)

col13,col14 = st.columns(2)
with col13:
    st.write("Vilion plot of section and Final Exam Marks")
    st.pyplot(fig7)
with col14:
    st.write("Bubble Chart: Study Hours vs Final Exam Marks (Size = Attendance)")
    st.pyplot(fig9)

col15,col16 = st.columns(2)
with col15:
    st.write("CDF of Final Exam Marks")
    st.pyplot(fig10)
with col16:
    st.write("HeatMap of Study Hour on Final Exam Marks with Section")
    st.pyplot(fig8)
