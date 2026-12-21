
import pandas as pd


class SkillGapAnalyzer:

    def analyze(self, candidate_skills, recommendations):

        # Convert candidate skills into lowercase
        candidate_skills = {
            skill.strip().lower()
            for skill in candidate_skills
        }

        # Count missing skills across recommended jobs
        missing_skill_counts = {}

        for skills_text in recommendations["skills_text"].dropna():

            job_skills = [
                skill.strip()
                for skill in skills_text.split("|")
                if skill.strip()
            ]

            for skill in job_skills:

                skill_key = skill.lower()

                if skill_key not in candidate_skills:

                    if skill_key not in missing_skill_counts:
                        missing_skill_counts[skill_key] = {
                            "skill": skill,
                            "count": 0
                        }

                    missing_skill_counts[skill_key]["count"] += 1

        # Create a sorted result
        results = pd.DataFrame([
            {
                "Missing Skill": item["skill"],
                "Jobs Requiring Skill": item["count"]
            }
            for item in missing_skill_counts.values()
        ])

        if not results.empty:
            results = results.sort_values(
                by="Jobs Requiring Skill",
                ascending=False
            ).reset_index(drop=True)

        return results


if __name__ == "__main__":
    print("CareerAI Skill Gap Analyzer is ready!")
