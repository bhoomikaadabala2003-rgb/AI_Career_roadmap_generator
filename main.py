import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os


load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    st.error("❌ GROQ_API_KEY not found in .env file.")
else:
    client = Groq(api_key=groq_api_key)


st.set_page_config(
    page_title="AI-Powered Career Roadmap Generator",
    page_icon="🎯",
    layout="centered",
)


st.markdown(
    """
    <h1 style='text-align:center; font-size:42px;'>🎯 AI-Powered Career Roadmap Generator</h1>
    <p style='text-align:center; font-size:18px;'>Get a personalised career roadmap based on your goals!</p>
    """,
    unsafe_allow_html=True,
)


with st.form("roadmap_form"):
    name = st.text_input("Your Name")
    experience = st.selectbox("Experience Level", ["Beginner", "Intermediate", "Advanced"])
    job_role = st.text_input("Target Job Role")
    goal = st.text_input("Career Goal (Optional)")

    submit = st.form_submit_button("Generate Roadmap")


if submit:
    if not name or not job_role:
        st.error("⚠️ Please fill in all required fields.")
    else:
        with st.spinner("⏳ Generating your personalised roadmap..."):
            try:
                prompt = f"""
                Create a detailed, step-by-step career roadmap for:
                Name: {name}
                Experience Level: {experience}
                Target Job Role: {job_role}
                Career Goal: {goal if goal else 'Not specified'}

                Include:
                - Skills to learn
                - Tools & technologies
                - Projects to build
                - 1, 3, 6 month learning timeline
                - Certifications to complete
                - Interview preparation guidelines
                """

                
                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[{"role": "user", "content": prompt}],
                )

                roadmap_text = response.choices[0].message.content

                st.success("Roadmap Generated Successfully! 🎉")
                st.markdown("### 📌 Your Career Roadmap")
                st.write(roadmap_text)

                st.session_state["roadmap"] = roadmap_text

            except Exception as e:
                st.error(f"❌ Error generating roadmap: {str(e)}")


if "roadmap" in st.session_state:
    st.markdown("---")
    st.markdown("### 📚 Do you want learning resources for your roadmap? (Yes / No)")

    user_choice = st.text_input("Enter Yes or No:")

    if user_choice:
        choice = user_choice.strip().lower()

        if choice == "yes":
            with st.spinner("⏳ Gathering resources..."):
                try:
                    resource_prompt = f"""
                    Provide the best learning resources for the following roadmap:

                    {st.session_state['roadmap']}

                    Include:
                    - Beginner friendly resources
                    - Free courses
                    - YouTube playlists
                    - Documentation links
                    - GitHub repos
                    - Practice websites
                    """

                    
                    res = client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[{"role": "user", "content": resource_prompt}],
                    )

                    resources = res.choices[0].message.content

                    st.markdown("### 📘 Recommended Learning Resources")
                    st.write(resources)

                except Exception as e:
                    st.error(f"❌ Error generating resources: {str(e)}")

        elif choice == "no":
            st.info("👍 Okay! Let me know anytime if you need resources.")
        else:
            st.warning("⚠️ Please enter only Yes or No.")
