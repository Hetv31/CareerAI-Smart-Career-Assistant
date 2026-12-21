
import os
import streamlit as st
import pandas as pd
import plotly.express as px
import pymupdf

from modules.resume_parser import ResumeParser
from modules.job_recommender import JobRecommender
from modules.skill_gap_analyzer import SkillGapAnalyzer
from modules.learning_roadmap import LearningRoadmap
from modules.pdf_report import PDFReport
from modules.ai_resume_reviewer import AIResumeReviewer


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CareerAI - Smart Career Assistant",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 CareerAI")

st.subheader(
    "AI-Powered Resume Analyzer & Job Recommendation System"
)

st.write(
    "Upload your resume, discover matching jobs, "
    "and identify skills to improve your career."
)

st.divider()


# --------------------------------------------------
# 2. INITIALIZE MODULES
# --------------------------------------------------

parser = ResumeParser()
analyzer = SkillGapAnalyzer()
learner = LearningRoadmap()


# Cache the recommendation engine.
# This avoids rebuilding TF-IDF vectors on every page interaction.

@st.cache_resource
def load_recommender():

    return JobRecommender(
        "data/careerai_jobs_github.csv"
    )


# Load PDF text

def extract_pdf_text(uploaded_file):

    document = pymupdf.open(
        stream=uploaded_file.getvalue(),
        filetype="pdf"
    )

    resume_text = ""

    for page in document:
        resume_text += page.get_text()

    document.close()

    return resume_text


# --------------------------------------------------
# 3. SIDEBAR NAVIGATION
# --------------------------------------------------

page = st.sidebar.radio(
    "Select a Section",
    [
        "Dashboard",
        "Resume Analyzer",
        "Job Recommendations",
        "Skill Gap Analysis",
        "Career Analytics",
        "AI Career Assistant"
    ]
)


# --------------------------------------------------
# 4. DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.markdown(
        """
        <div style="
            padding: 30px;
            border-radius: 15px;
            background: linear-gradient(120deg, #172554, #1e3a8a);
        ">
            <h1 style="color:white;">
                Welcome to CareerAI 🚀
            </h1>
            <p style="color:#dbeafe; font-size:18px;">
                Your intelligent AI-powered career assistant.
            </p>
            <p style="color:#dbeafe;">
                Analyze resumes | Discover jobs | Improve skills
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.subheader("CareerAI Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
         st.metric(
            "Available Job Records",
            f"{len(jobs_df):,}"
        )

    with col2:
        st.metric(
            "AI Modules",
            "3"
        )

    with col3:
        st.metric(
            "Recommendation Method",
            "TF-IDF"
        )

    st.divider()

    st.subheader("Explore CareerAI Features")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 📄 Resume Analyzer")

        st.write(
            "Upload your PDF resume and automatically "
            "extract technical skills."
        )

        st.markdown("### 💼 Job Recommendations")

        st.write(
            "Discover matching jobs based on your skills "
            "and experience."
        )

        st.markdown("### 🎓 AI Career Assistant")

        st.write(
            "Get AI resume feedback and personalized "
            "learning recommendations."
        )

    with col2:

        st.markdown("### 🎯 Skill Gap Analysis")

        st.write(
            "Identify missing skills from recommended jobs."
        )

        st.markdown("### 📊 Career Insights")

        st.write(
            "Understand job market trends and "
            "in-demand technical skills."
        )

    st.divider()

    st.caption(
        "CareerAI | AI/ML-Based Resume Analysis "
        "and Job Recommendation System"
    )


# --------------------------------------------------
# 5. RESUME ANALYZER
# --------------------------------------------------

elif page == "Resume Analyzer":

    st.header("📄 Resume Analyzer")

    st.write(
        "Upload your PDF resume to extract technical skills."
    )

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        key="resume_analyzer_upload"
    )

    if uploaded_file is not None:

        with st.spinner("Analyzing your resume..."):

            try:

                resume_text = extract_pdf_text(uploaded_file)

                skills = parser.extract_skills(resume_text)

                st.success("Resume analyzed successfully!")

                if skills:

                    st.subheader("Your Extracted Skills")

                    st.write(
                        f"**Total skills detected: {len(skills)}**"
                    )

                    columns = st.columns(3)

                    for index, skill in enumerate(skills):

                        with columns[index % 3]:
                            st.success(skill)

                else:

                    st.warning(
                        "No matching technical skills found."
                    )

                with st.expander("View Extracted Resume Text"):

                    st.text(resume_text)

            except Exception as error:

                st.error(f"Resume analysis failed: {error}")


# --------------------------------------------------
# 6. JOB RECOMMENDATIONS
# --------------------------------------------------

elif page == "Job Recommendations":

    st.header("💼 Smart Job Recommendations")

    st.write(
        "Find jobs based on your resume skills, "
        "preferred country and experience level."
    )

    @st.cache_data
    def load_filter_options():

        return pd.read_csv(
            "data/careerai_jobs_github.csv",
            usecols=["country", "experience_level"]
        )

    try:

        filter_df = load_filter_options()

        uploaded_file = st.file_uploader(
            "Upload your PDF resume",
            type=["pdf"],
            key="job_resume"
        )

        if uploaded_file is not None:

            resume_text = extract_pdf_text(uploaded_file)

            skills = parser.extract_skills(resume_text)

            if not skills:

                st.warning("No technical skills detected.")

            else:

                st.success("Resume analyzed successfully!")

                st.subheader("Your Detected Skills")

                st.write(", ".join(skills))

                st.divider()

                st.subheader("Customize Your Job Search")

                col1, col2 = st.columns(2)

                country_options = (
                    ["All Countries"]
                    + sorted(
                        filter_df["country"]
                        .dropna()
                        .unique()
                        .tolist()
                    )
                )

                experience_options = (
                    ["All Experience Levels"]
                    + sorted(
                        filter_df["experience_level"]
                        .dropna()
                        .unique()
                        .tolist()
                    )
                )

                with col1:

                    selected_country = st.selectbox(
                        "Preferred Country",
                        country_options
                    )

                with col2:

                    selected_experience = st.selectbox(
                        "Experience Level",
                        experience_options
                    )

                if st.button(
                    "🔍 Find Matching Jobs",
                    use_container_width=True
                ):

                    country_filter = (
                        None
                        if selected_country == "All Countries"
                        else selected_country
                    )

                    experience_filter = (
                        None
                        if selected_experience == "All Experience Levels"
                        else selected_experience
                    )

                    with st.spinner(
                        "Finding your best job matches..."
                    ):

                        recommender = load_recommender()

                        results = recommender.recommend_jobs(
                            skills,
                            top_n=10,
                            country=country_filter,
                            experience_level=experience_filter
                        )

                    st.divider()

                    st.subheader("Your Top Job Matches")

                    if results.empty:

                        st.warning(
                            "No matching jobs found. "
                            "Try changing your filters."
                        )

                    else:

                        st.success(
                            f"{len(results)} matching jobs found!"
                        )

                        for _, job in results.iterrows():

                            with st.container(border=True):

                                st.subheader(job["title"])

                                st.write(
                                    "**Company:**",
                                    job["company_name"]
                                )

                                st.write(
                                    "**Country:**",
                                    job["country"]
                                    if pd.notna(job["country"])
                                    else "Not specified"
                                )

                                st.write(
                                    "**Experience:**",
                                    job["experience_level"]
                                    if pd.notna(job["experience_level"])
                                    else "Not specified"
                                )

                                st.write(
                                    "**Similarity Score:**",
                                    f'{job["match_score"]}%'
                                )

                                st.progress(
                                    min(
                                        max(
                                            float(job["match_score"]) / 100,
                                            0.0
                                        ),
                                        1.0
                                    )
                                )

                                st.write(
                                    "**Required Skills:**",
                                    job["skills_text"]
                                )

    except Exception as error:

        st.error(f"Job recommendation error: {error}")


# --------------------------------------------------
# 7. SKILL GAP ANALYSIS
# --------------------------------------------------

elif page == "Skill Gap Analysis":

    st.header("🎯 Skill Gap Analysis")

    st.write(
        "Discover which technical skills you need to improve "
        "based on recommended jobs."
    )

    uploaded_file = st.file_uploader(
        "Upload your PDF resume",
        type=["pdf"],
        key="gap_resume"
    )

    if uploaded_file is not None:

        try:

            resume_text = extract_pdf_text(uploaded_file)

            skills = parser.extract_skills(resume_text)

            if not skills:

                st.warning("No technical skills detected.")

            else:

                st.success("Resume skills extracted!")

                st.write("**Your skills:**", ", ".join(skills))

                if st.button("Analyze My Skill Gaps"):

                    with st.spinner("Analyzing skill gaps..."):

                        recommender = load_recommender()

                        recommendations = recommender.recommend_jobs(
                            skills,
                            top_n=10
                        )

                        gaps = analyzer.analyze(
                            skills,
                            recommendations
                        )

                    st.divider()

                    st.subheader("Your Missing Skills")

                    if gaps.empty:

                        st.success(
                            "No skill gaps found in the recommended jobs."
                        )

                    else:

                        st.dataframe(
                            gaps,
                            use_container_width=True,
                            hide_index=True
                        )

                        st.subheader("Most Required Missing Skills")

                        chart_data = gaps.head(10)

                        fig = px.bar(
                            chart_data,
                            x="Jobs Requiring Skill",
                            y="Missing Skill",
                            orientation="h",
                            title="Top Missing Technical Skills"
                        )

                        fig.update_layout(
                            yaxis={
                                "categoryorder": "total ascending"
                            }
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

        except Exception as error:

            st.error(f"Skill gap analysis failed: {error}")


# --------------------------------------------------
# 8. CAREER ANALYTICS
# --------------------------------------------------

elif page == "Career Analytics":

    st.header("📊 Career Analytics Dashboard")

    st.write(
        "Explore job market trends and technical "
        "skills demanded by employers."
    )

    @st.cache_data
    def load_analytics_data():

        return pd.read_csv(
            "data/careerai_jobs_github.csv"
        )

    try:

        with st.spinner("Loading career analytics..."):

            df = load_analytics_data()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Job Records",
            f"{len(df):,}"
        )

        col2.metric(
            "Companies",
            f"{df['company_name'].nunique():,}"
        )

        col3.metric(
            "Countries",
            f"{df['country'].nunique():,}"
        )

        st.divider()

        # Top job roles

        st.subheader("🏆 Top 10 Job Roles")

        top_roles = (
            df["job_title_clean"]
            .dropna()
            .value_counts()
            .head(10)
            .reset_index()
        )

        top_roles.columns = ["Job Role", "Job Count"]

        fig_roles = px.bar(
            top_roles,
            x="Job Count",
            y="Job Role",
            orientation="h",
            title="Most Frequently Listed Job Roles"
        )

        fig_roles.update_layout(
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(
            fig_roles,
            use_container_width=True
        )

        st.divider()

        # Jobs by country

        st.subheader("🌍 Jobs by Country")

        top_countries = (
            df["country"]
            .dropna()
            .value_counts()
            .head(10)
            .reset_index()
        )

        top_countries.columns = ["Country", "Job Count"]

        fig_countries = px.bar(
            top_countries,
            x="Country",
            y="Job Count",
            title="Top 10 Countries in the Dataset"
        )

        st.plotly_chart(
            fig_countries,
            use_container_width=True
        )

        st.divider()

        # Most demanded skills

        st.subheader("🔥 Most Demanded Technical Skills")

        all_skills = (
            df["skills_text"]
            .dropna()
            .str.split("|")
            .explode()
            .str.strip()
        )

        all_skills = all_skills[all_skills != ""]

        top_skills = (
            all_skills
            .value_counts()
            .head(15)
            .reset_index()
        )

        top_skills.columns = ["Technical Skill", "Job Count"]

        fig_skills = px.bar(
            top_skills,
            x="Job Count",
            y="Technical Skill",
            orientation="h",
            title="Top 15 Skills Required by Employers"
        )

        fig_skills.update_layout(
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(
            fig_skills,
            use_container_width=True
        )

        st.caption(
            "Source: CareerAI cleaned job dataset. "
            "These are dataset frequencies, not live hiring statistics."
        )

    except Exception as error:

        st.error(f"Career analytics error: {error}")


# --------------------------------------------------
# 9. AI CAREER ASSISTANT
# --------------------------------------------------

elif page == "AI Career Assistant":

    st.header("🤖 AI Career Assistant")

    st.write(
        "Your personal career assistant powered by "
        "Google Gemini and Machine Learning."
    )

    st.info(
        "Upload your resume once to access AI Resume Review, "
        "Personalized Learning Roadmap and PDF Career Report."
    )

    st.warning(
        "When you request an AI review, your resume text is "
        "sent to Google's Gemini API. Avoid uploading confidential information."
    )

    # One resume uploader for both features

    uploaded_file = st.file_uploader(
        "📄 Upload Your Resume (PDF)",
        type=["pdf"],
        key="career_assistant_resume"
    )

    if uploaded_file is not None:

        try:

            resume_text = extract_pdf_text(uploaded_file)

            if not resume_text.strip():

                st.error(
                    "No readable text found. "
                    "Please upload a text-based PDF."
                )

            else:

                st.success("Resume uploaded successfully!")

                skills = parser.extract_skills(resume_text)

                if not skills:

                    st.warning(
                        "No technical skills detected in your resume."
                    )

                else:

                    st.subheader("Your Detected Skills")

                    st.write(", ".join(skills))

                    st.divider()

                    # --------------------------------
                    # FEATURE 1: AI RESUME REVIEW
                    # --------------------------------

                    st.subheader("✨ AI Resume Review")

                    st.write(
                        "Get personalized feedback, project suggestions, "
                        "ATS improvements and resume recommendations."
                    )

                    if st.button(
                        "Generate AI Resume Review",
                        use_container_width=True,
                        key="generate_ai_review"
                    ):

                        with st.spinner(
                            "Gemini is analyzing your resume..."
                        ):

                            reviewer = AIResumeReviewer()

                            feedback = reviewer.review_resume(
                                resume_text
                            )

                        if feedback.startswith(
                            "AI Resume Review Error:"
                        ):

                            st.error(feedback)

                        else:

                            st.session_state["ai_resume_feedback"] = feedback

                    if "ai_resume_feedback" in st.session_state:

                        st.markdown("### Your AI Resume Analysis")

                        st.markdown(
                            st.session_state["ai_resume_feedback"]
                        )

                    st.divider()

                    # --------------------------------
                    # FEATURE 2: LEARNING ROADMAP
                    # --------------------------------

                    st.subheader(
                        "🎓 Personalized Learning Roadmap"
                    )

                    st.write(
                        "Discover missing skills and learning "
                        "resources based on recommended jobs."
                    )

                    if st.button(
                        "Generate My Learning Roadmap",
                        use_container_width=True,
                        key="generate_learning_roadmap"
                    ):

                        with st.spinner(
                            "Analyzing your skills and recommended jobs..."
                        ):

                            recommender = load_recommender()

                            recommendations = recommender.recommend_jobs(
                                skills,
                                top_n=10
                            )

                            gaps = analyzer.analyze(
                                skills,
                                recommendations
                            )

                            missing_skills = (
                                gaps.head(10)["Missing Skill"].tolist()
                                if not gaps.empty
                                else []
                            )

                            roadmap = learner.generate_roadmap(
                                missing_skills
                            )

                            st.session_state["career_recommendations"] = recommendations

                            st.session_state["career_gaps"] = gaps

                            st.session_state["career_roadmap"] = roadmap

                            st.session_state["career_skills"] = skills

                    # Display saved roadmap

                    if "career_roadmap" in st.session_state:

                        recommendations = st.session_state[
                            "career_recommendations"
                        ]

                        gaps = st.session_state["career_gaps"]

                        roadmap = st.session_state["career_roadmap"]

                        skills = st.session_state["career_skills"]

                        st.markdown(
                            "### Your Learning Recommendations"
                        )

                        if not roadmap:

                            st.success(
                                "No skill gaps found in the "
                                "recommended jobs."
                            )

                        else:

                            for index, item in enumerate(
                                roadmap,
                                start=1
                            ):

                                with st.container(border=True):

                                    st.subheader(
                                        f"{index}. {item['Skill']}"
                                    )

                                    st.write(
                                        f"**Level:** {item['Learning Level']}"
                                    )

                                    st.write(
                                        f"**Duration:** "
                                        f"{item['Estimated Duration']}"
                                    )

                                    st.markdown(
                                        f"[Start Learning]({item['Learning Resource']})"
                                    )

                        st.success(
                            "Your learning roadmap is ready!"
                        )

                        # --------------------------------
                        # FEATURE 3: PDF CAREER REPORT
                        # --------------------------------

                        st.divider()

                        st.subheader(
                            "📄 Download Your Career Report"
                        )

                        report_generator = PDFReport()

                        report_path = (
                            "reports/careerai_career_report.pdf"
                        )

                        os.makedirs(
                            "reports",
                            exist_ok=True
                        )

                        report_generator.generate_report(
                            file_path=report_path,
                            candidate_skills=skills,
                            recommendations=recommendations,
                            skill_gaps=gaps,
                            roadmap=roadmap
                        )

                        with open(report_path, "rb") as pdf_file:

                            st.download_button(
                                label="⬇️ Download Career Report (PDF)",
                                data=pdf_file,
                                file_name="CareerAI_Career_Report.pdf",
                                mime="application/pdf",
                                key="download_career_report"
                            )

        except Exception as error:

            st.error(
                f"AI Career Assistant error: {error}"
            )
