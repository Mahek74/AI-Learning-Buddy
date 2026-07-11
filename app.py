import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# ==========================
# Load API Key
# ==========================
load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

# ==========================
# Page Configuration
# ==========================
st.set_page_config(
    page_title="AI Learning Buddy",
    page_icon="🤖",
    layout="wide"
)

# ==========================
# Custom CSS
# ==========================
st.markdown("""
<style>

.main{
    background-color:#0E1117;
}

.big-font{
    font-size:40px;
    font-weight:bold;
    color:#4CAF50;
}

.answer-box{
    padding:15px;
    border-radius:10px;
    background:#1E1E1E;
}

</style>
""", unsafe_allow_html=True)

# ==========================
# Sidebar
# ==========================
st.sidebar.title("🤖 AI Learning Buddy")

st.sidebar.write("Learn Python Basics using AI")

activity = st.sidebar.selectbox(
    "Choose Activity",
    (
        "Explain Concept",
        "Real-Life Example",
        "Generate Quiz",
        "Ask Anything"
    )
)

st.sidebar.markdown("---")

st.sidebar.info("""
**Developer:** Mahek Patel

### Technology Used

- Python
- Streamlit
- Gemini API
""")

# ==========================
# Main Page
# ==========================
st.markdown("<p class='big-font'>🤖 AI Learning Buddy</p>", unsafe_allow_html=True)

st.write("""
Welcome!

This AI Buddy helps beginners learn Python Basics in a simple and interactive way.
""")

st.markdown("---")

topic = st.text_input(
    "Enter Topic",
    value="Python Basics"
)

question = st.text_area(
    "Enter your Question",
    placeholder="Example: What is Python?"
)

generate = st.button("🚀 Generate")

st.markdown("---")

# ==========================
# Generate Response
# ==========================

if generate:

    if topic.strip() == "":
        st.warning("Please enter a topic.")
        st.stop()

    if activity == "Ask Anything" and question.strip() == "":
        st.warning("Please enter your question.")
        st.stop()

    with st.spinner("Generating response..."):

        if activity == "Explain Concept":

            prompt = f"""
You are PyBuddy, an AI tutor.

Explain the topic:

{topic}

Use simple English.

Include:

1. Definition
2. Key Features
3. Advantages
4. Python Code Example
5. Output
6. Summary

Make it beginner friendly.
"""

        elif activity == "Real-Life Example":

            prompt = f"""
Explain {topic} using a real-life example.

Use beginner-friendly language.

Include one simple Python code example.
"""

        elif activity == "Generate Quiz":

            prompt = f"""
Generate 5 MCQs on:

{topic}

Rules:

- Four options
- Correct Answer
- One-line Explanation
"""

        else:

            prompt = f"""
You are a Python tutor.

Answer this question:

{question}

Explain in simple English.

Include:

- Explanation
- Python Code
- Output
- Summary
"""

        try:

            response = model.generate_content(prompt)

            answer = response.text

            st.success("Response Generated Successfully!")

            st.markdown("## 📖 Answer")

            st.markdown(answer)

        except Exception as e:

            st.error(f"Error: {e}")

# ==========================
# Footer
# ==========================

st.markdown("---")

st.caption("Made with ❤️ using Streamlit + Gemini API")