import streamlit as st
from PyPDF2 import PdfReader

# Page Title
st.set_page_config(page_title="AI Resume Analyzer")

st.title("📄 AI Resume Analyzer")

# Upload Resume
uploaded_file = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)

# Skills Database
skills = [
    "python",
    "sql",
    "excel",
    "power bi",
    "streamlit",
    "machine learning",
    "data analysis",
    "pandas",
    "numpy",
    "mysql"
]

if uploaded_file is not None:

    # Read PDF
    reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text

    # Display Resume Text
    st.subheader("Resume Content")
    st.text_area(
        "Extracted Text",
        resume_text,
        height=200
    )

    # Find Skills
    found_skills = []

    for skill in skills:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    # Resume Score
    score = (len(found_skills) / len(skills)) * 100

    st.subheader("Resume Score")
    st.progress(int(score))
    st.write(f"Score: {score:.0f}%")

    # Skills Found
    st.subheader("Skills Found")

    if found_skills:
        st.success(", ".join(found_skills))
    else:
        st.error("No matching skills found.")

    # Missing Skills
    missing_skills = []

    for skill in skills:
        if skill not in found_skills:
            missing_skills.append(skill)

    st.subheader("Missing Skills")

    if missing_skills:
        st.warning(", ".join(missing_skills))

    # Suggestions
    st.subheader("Suggestions")

    if score < 40:
        st.error(
            "Add more technical skills, projects, and certifications."
        )

    elif score < 70:
        st.info(
            "Good resume. Add more relevant skills and achievements."
        )

    else:
        st.success(
            "Excellent resume! Keep it updated."
        )

else:
    st.info("Please upload a PDF resume.")