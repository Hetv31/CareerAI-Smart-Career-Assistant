
# 🚀 CareerAI – AI-Powered Resume Analyzer & Job Recommendation System

CareerAI is an intelligent career assistance platform built using Python, Machine Learning, NLP, and Generative AI.

It analyzes resumes, recommends suitable jobs, identifies skill gaps, and generates personalized learning roadmaps.

## ✨ Features

- **Resume Analyzer:** Extracts text and identifies technical skills from PDF resumes.
- **Job Recommendations:** Uses TF-IDF and cosine similarity to recommend relevant jobs.
- **Skill Gap Analysis:** Identifies skills missing from a candidate's profile.
- **Career Analytics:** Visualizes job-market trends and in-demand skills.
- **AI Resume Reviewer:** Uses Google Gemini to review resumes and suggest improvements.
- **Learning Roadmap:** Provides learning resources and estimated learning durations.
- **PDF Career Report:** Generates downloadable career reports.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas and NumPy
- Scikit-learn
- TF-IDF and Cosine Similarity
- PyMuPDF
- Plotly
- Google Gemini API

## 📂 Project Structure

```text
CareerAI/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── careerai_jobs_github.csv
├── modules/
├── models/
├── assets/
├── reports/
└── .gitignore
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd CareerAI
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it on Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Configure your Gemini API key in a `.env` file:

```text
GEMINI_API_KEY=your_api_key_here
```

7. Run the application:

```bash
streamlit run app.py
```

## 📊 Dataset

The project uses a public global job-postings dataset from Hugging Face.

The GitHub version contains a curated sample of 20,000 job records.

## 🧠 Machine Learning Method

CareerAI uses:
- TF-IDF vectorization
- Cosine similarity
- Skill extraction
- Skill gap analysis

Google Gemini provides generative AI-powered resume feedback.

## ⚠️ Limitations

- Job recommendations are based on dataset similarity, not hiring probability.
- The dataset is a historical snapshot, not a live job feed.
- Resume skill extraction uses keyword matching.
- Gemini feedback requires an API key.

## 👨‍💻 Project Purpose

Developed as an AI/ML and Generative AI portfolio project to demonstrate practical skills in Python, NLP, Machine Learning, and application development.
