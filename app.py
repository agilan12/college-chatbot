import streamlit as st

st.set_page_config(page_title="College Chatbot")
st.title("🎓 College Chatbot")
st.write("Hi! Ask me anything about our college!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["text"])

q = st.chat_input("Type your question here...")

if q:
    st.session_state.messages.append({"role": "user", "text": q})
    st.chat_message("user").write(q)

    q = q.lower()
    if "fee" in q or "fees" in q:
        ans = "Fees: Rs. 25,000 per semester. You can pay at the office from 9 AM to 4 PM."
    elif "timing" in q or "time" in q or "open" in q:
        ans = "College Timing: 9:00 AM to 4:00 PM. Saturday is a half day."
    elif "exam" in q:
        ans = "Exam timetable is available on the notice board and college website. Hall ticket is compulsory."
    elif "hostel" in q:
        ans = "Yes, we have separate hostels for boys and girls with mess facility."
    elif "course" in q or "courses" in q:
        ans = "We offer BCA, BSc Computer Science, B.Com and BA English."
    elif "admission" in q:
        ans = "Admission is open! Please visit the college office with your marksheet and TC."
    elif "hi" in q or "hello" in q or "hey" in q:
        ans = "Hello! How can I help you? Ask about Fees, Timing, Exam, Hostel or Courses."
    else:
        ans = "Sorry, I don't know that. Please ask about Fees, Timing, Exam, Hostel or Courses."

    st.session_state.messages.append({"role": "assistant", "text": ans})
    st.chat_message("assistant").write(ans)