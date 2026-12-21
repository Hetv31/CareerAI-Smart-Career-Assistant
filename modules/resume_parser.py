
import pymupdf
import re


class ResumeParser:

    def extract_text(self, pdf_path):
        """Extract text from a PDF resume."""

        text = ""

        try:
            document = pymupdf.open(pdf_path)

            for page in document:
                text += page.get_text()

            document.close()

            return text

        except Exception as error:
            print("Error reading resume:", error)
            return ""

    def extract_skills(self, resume_text):
        """Identify technical skills from resume text."""

        skills_database = [
            "Python", "Java", "C++", "C", "JavaScript",
            "HTML", "CSS", "PHP", "SQL", "MySQL",
            "MongoDB", "Machine Learning", "Deep Learning",
            "Artificial Intelligence", "Generative AI", "LLM",
            "NLP", "TensorFlow", "Keras", "PyTorch",
            "Scikit-learn", "Pandas", "NumPy",
            "Data Analysis", "Data Science",
            "Power BI", "Tableau", "Excel",
            "AWS", "Azure", "Google Cloud",
            "Docker", "Kubernetes", "Git", "GitHub",
            "Streamlit", "Flask", "Django",
            "React", "Node.js", "REST API",
            "Data Structures", "Algorithms",
            "Computer Vision", "MLOps"
        ]

        found_skills = []
        resume_text_lower = resume_text.lower()

        for skill in skills_database:

            pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

            if re.search(pattern, resume_text_lower):
                found_skills.append(skill)

        return sorted(set(found_skills))


if __name__ == "__main__":

    parser = ResumeParser()

    resume_path = "sample_resume.pdf"

    text = parser.extract_text(resume_path)

    skills = parser.extract_skills(text)

    print("\nEXTRACTED RESUME SKILLS:")

    for skill in skills:
        print("-", skill)
