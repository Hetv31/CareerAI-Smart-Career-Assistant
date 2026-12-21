
class LearningRoadmap:

    def __init__(self):

        self.learning_resources = {

            "python": {
                "level": "Beginner",
                "duration": "2-3 weeks",
                "resource": "https://www.python.org/about/gettingstarted/"
            },

            "sql": {
                "level": "Beginner",
                "duration": "1-2 weeks",
                "resource": "https://www.w3schools.com/sql/"
            },

            "machine learning": {
                "level": "Intermediate",
                "duration": "3-4 weeks",
                "resource": "https://scikit-learn.org/stable/tutorial/"
            },

            "java": {
                "level": "Beginner",
                "duration": "2-3 weeks",
                "resource": "https://dev.java/learn/"
            },

            "react": {
                "level": "Intermediate",
                "duration": "2-3 weeks",
                "resource": "https://react.dev/learn"
            },

            "vue.js": {
                "level": "Intermediate",
                "duration": "2 weeks",
                "resource": "https://vuejs.org/guide/"
            },

            "django": {
                "level": "Intermediate",
                "duration": "2-3 weeks",
                "resource": "https://docs.djangoproject.com/en/stable/intro/"
            },

            "aws": {
                "level": "Intermediate",
                "duration": "3-4 weeks",
                "resource": "https://skillbuilder.aws/"
            },

            "docker": {
                "level": "Intermediate",
                "duration": "1-2 weeks",
                "resource": "https://docs.docker.com/get-started/"
            },

            "git": {
                "level": "Beginner",
                "duration": "3-5 days",
                "resource": "https://git-scm.com/doc"
            },

            "pandas": {
                "level": "Beginner",
                "duration": "1 week",
                "resource": "https://pandas.pydata.org/docs/getting_started/"
            },

            "numpy": {
                "level": "Beginner",
                "duration": "1 week",
                "resource": "https://numpy.org/learn/"
            },

            "tailwind css": {
                "level": "Beginner",
                "duration": "1 week",
                "resource": "https://tailwindcss.com/docs"
            },

            "php": {
                "level": "Beginner",
                "duration": "2 weeks",
                "resource": "https://www.php.net/manual/en/getting-started.php"
            },

            "node.js": {
                "level": "Intermediate",
                "duration": "2 weeks",
                "resource": "https://nodejs.org/en/learn"
            },

            "html": {
                "level": "Beginner",
                "duration": "3-5 days",
                "resource": "https://developer.mozilla.org/en-US/docs/Learn_web_development"
            },

            "css": {
                "level": "Beginner",
                "duration": "1 week",
                "resource": "https://developer.mozilla.org/en-US/docs/Web/CSS"
            }
        }

    def generate_roadmap(self, missing_skills):

        roadmap = []

        for skill in missing_skills:

            skill_key = skill.lower().strip()

            if skill_key in self.learning_resources:

                details = self.learning_resources[skill_key]

            else:

                details = {
                    "level": "Explore",
                    "duration": "1-2 weeks",
                    "resource": (
                        "https://www.google.com/search?q="
                        + skill.replace(" ", "+")
                        + "+tutorial"
                    )
                }

            roadmap.append({

                "Skill": skill,

                "Learning Level": details["level"],

                "Estimated Duration": details["duration"],

                "Learning Resource": details["resource"]

            })

        return roadmap


if __name__ == "__main__":

    learner = LearningRoadmap()

    missing_skills = [
        "SQL",
        "React",
        "Docker",
        "Machine Learning"
    ]

    roadmap = learner.generate_roadmap(missing_skills)

    for item in roadmap:

        print("\nSkill:", item["Skill"])
        print("Level:", item["Learning Level"])
        print("Duration:", item["Estimated Duration"])
        print("Resource:", item["Learning Resource"])
