import streamlit as st
import pandas as pd
import os

FILE_NAME = 'student_data.csv'

def load_data():
    if not os.path.exists(FILE_NAME):
        return pd.DataFrame(columns=['Name', 'Subject', 'Score'])
    return pd.read_csv(FILE_NAME)

def save_data(name, subject, score):
    df = load_data()
    
    new_data = pd.DataFrame([{'Name': name, 'Subject': subject, 'Score': score}])
    
    df = pd.concat([df, new_data], ignore_index=True)
    
    df = df.sort_values(by='Score', ascending=False)
    
    df.to_csv(FILE_NAME, index=False)
    
    return df

st.set_page_config(page_title="Student Gradebook")
st.title("📚 Student Grade Management")
st.markdown("Enter student details below. The list sorts by score automatically.")

with st.form("entry_form", clear_on_submit=True):
    col1, col2, col3 = st.columns(3)
    
    with col1:
        name_input = st.text_input("Student Name")
    with col2:
        subject_input = st.selectbox("Subject", ["Math", "Science", "History", "English"])
    with col3:
        score_input = st.number_input("Score (0-100)", min_value=0, max_value=100)
        
    submitted = st.form_submit_button("Add Student")

if submitted:
    if name_input:
        save_data(name_input, subject_input, score_input)
        st.success(f"Added {name_input} successfully!")
    else:
        st.error("Please enter a name.")

st.divider()
st.subheader("Current Records (Sorted by Score)")

current_data = load_data()

if not current_data.empty:
    st.dataframe(current_data, use_container_width=True)
else:
    st.info("No records found in CSV yet.")