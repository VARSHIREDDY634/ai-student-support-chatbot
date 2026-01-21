import streamlit as st

st.title("AI Student Support Chatbot")

question = st.text_input("Ask your question")

if question:
    q = question.lower()

    if "course" in q:
        st.write("We offer courses in Computer Science, AI, Data Science, Electronics, and Mechanical Engineering.")
    elif "admission" in q:
        st.write("Admissions are based on entrance exams and merit. Please check the official website for dates.")
    elif "fee" in q:
        st.write("The fee structure varies by course. Scholarships are available for eligible students.")
    elif "placement" in q:
        st.write("Our college has excellent placement records with top companies visiting every year.")
    else:
        st.write("Please contact the admissions office for more detailed information.")
