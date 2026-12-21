
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


class PDFReport:

    def generate_report(
        self,
        file_path,
        candidate_skills,
        recommendations,
        skill_gaps,
        roadmap
    ):

        document = SimpleDocTemplate(
            file_path,
            pagesize=A4,
            rightMargin=40,
            leftMargin=40,
            topMargin=40,
            bottomMargin=40
        )

        styles = getSampleStyleSheet()

        title_style = ParagraphStyle(
            "ReportTitle",
            parent=styles["Title"],
            alignment=TA_CENTER,
            textColor=colors.HexColor("#2563EB"),
            fontSize=22
        )

        story = []

        # Report title
        story.append(
            Paragraph("CareerAI Career Analysis Report", title_style)
        )

        story.append(Spacer(1, 20))

        # Candidate skills
        story.append(Paragraph(
            "<b>1. Detected Resume Skills</b>",
            styles["Heading2"]
        ))

        skills_text = ", ".join(candidate_skills) if candidate_skills else "No skills detected."

        story.append(Paragraph(skills_text, styles["BodyText"]))
        story.append(Spacer(1, 15))

        # Recommended jobs
        story.append(Paragraph(
            "<b>2. Recommended Jobs</b>",
            styles["Heading2"]
        ))

        job_data = [
            ["Job Title", "Company", "Country", "Match Score"]
        ]

        for _, job in recommendations.head(10).iterrows():

            job_data.append([
                str(job.get("title", ""))[:45],
                str(job.get("company_name", ""))[:30],
                str(job.get("country", ""))[:20],
                f"{job.get('match_score', 0)}%"
            ])

        job_table = Table(
            job_data,
            colWidths=[145, 120, 100, 80],
            repeatRows=1
        )

        job_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2563EB")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("PADDING", (0, 0), (-1, -1), 6),
            ("VALIGN", (0, 0), (-1, -1), "TOP")
        ]))

        story.append(job_table)
        story.append(Spacer(1, 15))

        # Skill gaps
        story.append(Paragraph(
            "<b>3. Skills to Improve</b>",
            styles["Heading2"]
        ))

        if skill_gaps.empty:
            story.append(Paragraph(
                "No skill gaps found in the recommended jobs.",
                styles["BodyText"]
            ))
        else:
            for _, gap in skill_gaps.head(10).iterrows():
                story.append(Paragraph(
                    f"• {gap['Missing Skill']} - "
                    f"Required by {gap['Jobs Requiring Skill']} recommended jobs",
                    styles["BodyText"]
                ))

        story.append(Spacer(1, 15))

        # Learning roadmap
        story.append(Paragraph(
            "<b>4. Personalized Learning Roadmap</b>",
            styles["Heading2"]
        ))

        if not roadmap:
            story.append(Paragraph(
                "No learning roadmap available.",
                styles["BodyText"]
            ))
        else:
            for item in roadmap:
                story.append(Paragraph(
                    f"<b>{item['Skill']}</b> - "
                    f"{item['Learning Level']} - "
                    f"{item['Estimated Duration']}",
                    styles["BodyText"]
                ))

                story.append(Paragraph(
                    f"Resource: {item['Learning Resource']}",
                    styles["BodyText"]
                ))

                story.append(Spacer(1, 6))

        story.append(Spacer(1, 20))

        story.append(Paragraph(
            "<i>Note: CareerAI recommendations are based on "
            "a historical job dataset and TF-IDF similarity. "
            "Match scores are not hiring probabilities. "
            "Please verify job availability independently.</i>",
            styles["Italic"]
        ))

        document.build(story)

        return file_path
