import streamlit as st

st.set_page_config()


st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #F0F5FA;
}

/* Main Headings */
h1, h2, h3 {
    color: #12345A !important;
    font-weight: 800 !important;
}

/* Main Title */
h1 {
    text-align: center;
}

/* Normal Text */
.stMarkdown p,
.stMarkdown li {
    color: #243B53 !important;
    font-size: 16px;
}

/* Input Labels */
.stTextInput label,
.stSelectbox label {
    color: #12345A !important;
    font-weight: bold !important;
}

/* Input Boxes */
.stTextInput input {
    background-color: #FFFFFF !important;
    color: #12345A !important;
    border: 1px solid #B5C9DD !important;
}

/* Dropdown */
.stSelectbox div[data-baseweb="select"] {
    color: #12345A !important;
    background-color: #FFFFFF !important;
}

/* Matching Percentage */
[data-testid="stMetricLabel"] {
    color: #243B53 !important;
    font-weight: bold !important;
}

[data-testid="stMetricValue"] {
    color: #1769AA !important;
    font-weight: bold !important;
}

/* Buttons */
.stButton > button {
    background-color: #1769AA !important;
    color: #FFFFFF !important;
    border-radius: 8px;
    border: none;
    font-weight: bold;
    width: 100%;
}

/* Button Hover */
.stButton > button:hover {
    background-color: #12345A !important;
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)
page_title="Job Skill Matcher",
page_icon="💼",
layout="wide"


st.title("💼 Job Skill Matcher")

st.write(
    "Find suitable job opportunities based on your skills."
)

st.subheader("Enter Your Details")

name = st.text_input("Enter your name")

job_roles = {
    "Python Developer": [
        "Python", "SQL", "Django", "Git"
    ],
    "Web Developer": [
        "HTML", "CSS", "JavaScript", "React"
    ],
    "Data Analyst": [
        "Python", "SQL", "Excel", "Power BI"
    ],
    "Software Developer": [
        "Python", "Java", "SQL", "Git"
    ]
}
skill_recommendations = {
    "Python": "Practise Python coding.",
    "Java": "Learn Java and OOP concepts.",
    "SQL": "Practise database queries.",
    "Git": "Learn Git and GitHub.",
    "Data Structures": "Practise DSA problems.",
    "OOP": "Learn classes, objects and inheritance."
}


job = st.selectbox(
    "Select your preferred job role",
    list(job_roles.keys())
)

skills = st.text_input(
    "Enter your skills (separated by commas)",
    placeholder="Example: Python, SQL, HTML"
)

if st.button("Find My Job Match"):

    if not name.strip() or not skills.strip():
        st.warning("Please enter your name and skills.")

    else:
        user_skills = {
            skill.strip().lower()
            for skill in skills.split(",")
            if skill.strip()
        }

        required_skills = job_roles[job]

        matched = [
            skill for skill in required_skills
            if skill.lower() in user_skills
        ]

        missing = [
            skill for skill in required_skills
            if skill.lower() not in user_skills
        ]

        percentage = (
            len(matched) / len(required_skills)
        ) * 100

        st.success(f"Hello {name}! Here is your result.")

        st.subheader("Job Matching Result")
        
    
        st.metric(
            "Matching Percentage",
            f"{percentage:.0f}%"
        )

        st.progress(percentage / 100)
        st.subheader("Job Readiness Status")

        if percentage <= 40:
            st.warning("Beginner - Keep learning new skills.")

        elif percentage <= 70:
            st.info("Developing - Improve your technical skills.")

        elif percentage < 100:
            st.info("Almost Ready - Practise your missing skills.")

        else:
            st.success("Excellent - All required skills matched!")

        st.write("### Matched Skills")
        if matched:
            st.write(", ".join(matched))
        else:
            st.write("No matching skills found.")

        # Missing Skills
        st.subheader("Missing Skills")

        if missing:
            for skill in missing:
                st.markdown(
                    f"❌ {skill}",
                )
        else:
            st.success("🎉 No Missing Skills!")
            st.write(
                "You have successfully matched all the required skills."
            )
        # Recommended Skills
        st.subheader("Recommended Skills to Learn")

        if missing:
            for skill in missing:
                recommendation = skill_recommendations.get(
            skill,
            "Learn and practise this skill."
                )

                st.info(f"📚 {skill}: {recommendation}")

        else:
            st.success(
                "All required skills are matched!"
            )
        st.info(f"Selected Job Role: {job}")