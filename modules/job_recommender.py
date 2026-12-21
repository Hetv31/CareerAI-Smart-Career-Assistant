
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class JobRecommender:

    def __init__(self, dataset_path):

        print("Loading CareerAI job dataset...")

        self.df = pd.read_csv(dataset_path)

        # Keep records containing extracted skills
        self.df = self.df[
            self.df["skills_text"].notna() &
            (self.df["skills_text"].str.strip() != "")
        ].copy()

        # Prepare text for recommendation
        self.df["combined_text"] = (
            self.df["job_title_clean"].fillna("") + " " +
            self.df["skills_text"].fillna("") + " " +
            self.df["minimum_qualifications"].fillna("")
        )

        # Initialize TF-IDF
        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            max_features=30000,
            ngram_range=(1, 2),
            min_df=2
        )

        print("Building TF-IDF vectors...")

        self.job_vectors = self.vectorizer.fit_transform(
            self.df["combined_text"]
        )

        print("Recommendation engine ready!")
        print("Available jobs:", len(self.df))

    
    def recommend_jobs(
        self,
        candidate_skills,
        top_n=10,
        country=None,
        experience_level=None
    ):

        candidate_text = " ".join(candidate_skills)

        candidate_vector = self.vectorizer.transform(
            [candidate_text]
        )

        scores = cosine_similarity(
            candidate_vector,
            self.job_vectors
        ).flatten()

        # Start with all available job records
        eligible = pd.Series(
            True,
            index=self.df.index
        )

        # Apply country filter
        if country:
            eligible &= (
                self.df["country"]
                .fillna("")
                .str.lower()
                == country.lower()
            )

        # Apply experience filter
        if experience_level:
            eligible &= (
                self.df["experience_level"]
                .fillna("")
                .str.lower()
                == experience_level.lower()
            )

        # Keep only eligible jobs
        eligible_positions = [
            position
            for position, is_eligible in enumerate(eligible)
            if is_eligible
        ]

        if not eligible_positions:
            return pd.DataFrame(
                columns=[
                    "title",
                    "company_name",
                    "country",
                    "experience_level",
                    "skills_text",
                    "match_score"
                ]
            )

        # Calculate matching scores
        eligible_scores = scores[eligible_positions]

        # Sort from highest to lowest score
        ranked_positions = [
            eligible_positions[i]
            for i in eligible_scores.argsort()[::-1]
        ]

        # Select jobs with positive similarity
        ranked_positions = [
            position
            for position in ranked_positions
            if scores[position] > 0
        ][:top_n]

        results = self.df.iloc[ranked_positions].copy()

        results["match_score"] = (
            scores[ranked_positions] * 100
        ).round(2)

        return results[
            [
                "title",
                "company_name",
                "country",
                "experience_level",
                "skills_text",
                "match_score"
            ]
        ].reset_index(drop=True)


# Test the recommendation engine
if __name__ == "__main__":

    recommender = JobRecommender(
        "data/careerai_jobs_cleaned.csv"
    )

    candidate_skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Pandas",
        "NumPy",
        "Data Analysis"
    ]

    recommendations = recommender.recommend_jobs(
        candidate_skills,
        top_n=10
    )

    print("\n======================================")
    print("CAREERAI - JOB RECOMMENDATIONS")
    print("======================================")

    print(recommendations.to_string(index=False))
