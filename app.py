import streamlit as st
from src.generator import generate_comments

st.set_page_config(page_title="AI Code Comment Generator")

st.title("💻 AI Code Comment Generator")

language = st.selectbox(
    "Programming Language",
    [
        "Python",
        "Java",
        "JavaScript",
        "C++",
        "C#",
        "Go",
        "SQL"
    ]
)

code = st.text_area(
    "Paste Your Code",
    height=300,
    placeholder="Paste your source code here..."
)

if st.button("Generate Comments"):

    if code:

        result = generate_comments(code, language)

        st.subheader("Commented Code")

        st.code(result)

    else:
        st.warning("Please paste some code.")