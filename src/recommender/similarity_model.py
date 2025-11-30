import pandas as pd

class JobRecommender:
    def __init__(self):
        self.jobs_df = None
        self.tfidf_matrix = None
        self.vectorizer = None

    def fit(self, jobs_df: pd.DataFrame):
        """
        Fits the recommender model on the job data.
        
        Args:
            jobs_df (pd.DataFrame): DataFrame containing job postings.
        """
        self.jobs_df = jobs_df
        # TODO: Implement TF-IDF vectorization
        pass

    def recommend(self, skills_text: str, top_k: int = 5) -> pd.DataFrame:
        """
        Recommends jobs based on the input skills text.
        
        Args:
            skills_text (str): Text describing the candidate's skills.
            top_k (int): Number of recommendations to return.
            
        Returns:
            pd.DataFrame: Top K recommended jobs.
        """
        # TODO: Implement similarity computation
        return pd.DataFrame()
