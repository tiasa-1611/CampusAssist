import streamlit as st

st.set_page_config(page_title="CampusAssist", page_icon="🎓", layout="wide")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "feedback" not in st.session_state:
    st.session_state.feedback = []

faq = {
    "examination": "For examination schedules, guidelines and results, please refer to the official university portal or contact the examination department.",
    "attendance": "Attendance requirements depend on current university regulations. Please confirm the applicable rules with your department.",
    "admission": "For admission procedures and required documents, contact the admissions office or visit the official university website.",
    "library": "The university library provides access to books, journals and academic resources. Contact the library for timings and borrowing rules.",
    "placement": "The placement department shares information about recruitment drives, company eligibility, internships and placement preparation.",
    "fees": "For fee structure, payment deadlines and receipts, contact the university accounts department.",
    "calendar": "Please refer to the official academic calendar for semester schedules, holidays and important dates.",
    "certificate": "For bonafide certificates and other academic documents, contact the university administration office."
}

def get_answer(question):
    question = question.lower()
    for keyword, answer in faq.items():
        if keyword in question:
            return answer
    return "I could not find verified information. Please contact the relevant university department."

def ask_question(question):
    st.session_state.messages.append({"role": "user", "content": question})
    st.session_state.messages.append({"role": "assistant", "content": get_answer(question)})

st.title("🎓 CampusAssist")
st.subheader("Your Smart University Student Support Assistant")
st.write("One place to find guidance about university services, academics and student support.")
st.divider()

col1, col2, col3 = st.columns(3)
col1.metric("Support Categories", "8")
col2.metric("Assistant Status", "Active")
col3.metric("Platform", "Web Based")

st.divider()
st.markdown("### 📚 Student Support Services")

items = [
    ("📝 Examinations", "examination"),
    ("📊 Attendance", "attendance"),
    ("🎓 Admissions", "admission"),
    ("📖 Library", "library"),
    ("💼 Placements", "placement"),
    ("💰 Fees", "fees"),
    ("📅 Academic Calendar", "calendar"),
    ("📄 Certificates", "certificate")
]

categories = st.columns(4)
for i, (label, keyword) in enumerate(items):
    with categories[i % 4]:
        if st.button(label, use_container_width=True, key=f"cat_{i}"):
            ask_question("Tell me about " + keyword)
            st.rerun()

st.divider()
st.markdown("### 💡 Suggested Questions")

suggestions = [
    "Tell me about placements",
    "What are examination guidelines?",
    "How can I check attendance?",
    "Tell me about library services"
]

suggestion_cols = st.columns(2)
for i, prompt in enumerate(suggestions):
    with suggestion_cols[i % 2]:
        if st.button(prompt, key=f"suggest_{i}", use_container_width=True):
            ask_question(prompt)
            st.rerun()

st.divider()
st.markdown("### 💬 Chat with CampusAssist")
st.caption("Ask questions about university services.")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

question = st.chat_input("Type your question here...")
if question:
    ask_question(question)
    st.rerun()

st.divider()
st.markdown("### ❓ Frequently Asked Questions")

faq_questions = [
    ("How can I find examination information?", "examination"),
    ("Where can I check attendance requirements?", "attendance"),
    ("How can I get admission information?", "admission"),
    ("How can I contact the placement department?", "placement"),
    ("How can I get a bonafide certificate?", "certificate")
]

for question_text, keyword in faq_questions:
    with st.expander(question_text):
        st.write(get_answer(keyword))

st.divider()
st.markdown("### ⭐ Student Feedback")

rating = st.radio(
    "How useful was CampusAssist?",
    ["Excellent", "Good", "Average", "Needs Improvement"],
    horizontal=True
)

if st.button("Submit Feedback"):
    st.session_state.feedback.append(rating)
    st.success("Thank you! Your feedback has been recorded for this demo session.")

with st.sidebar:
    st.title("🎓 CampusAssist")
    st.markdown("### About the Project")
    st.write("A university student support assistant.")

    st.markdown("### Technologies")
    st.write("- Python")
    st.write("- Streamlit")
    st.write("- FAQ Knowledge Base")
    st.write("- LLM Integration (planned)")

    st.markdown("### 📊 Session Analytics")
    st.write("Questions asked:", len(st.session_state.messages) // 2)
    st.write("Feedback received:", len(st.session_state.feedback))

    st.info("Demo prototype using illustrative FAQ answers. Live LLM integration is planned.")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

