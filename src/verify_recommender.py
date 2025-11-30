import pandas as pd
import sys
from pathlib import Path

# Add project root to python path
sys.path.append(str(Path(__file__).parent.parent))

from src.recommender.similarity_model import recommend_jobs_for_candidate, parse_candidate_skills

def test_recommender():
    print("Testing Recommender System...")
    
    # Mock Data
    data = {
        "job_id": ["1", "2", "3"],
        "job_title": ["Python Dev", "React Dev", "Data Scientist"],
        "company": ["Tech Corp", "Web Solutions", "AI Inc"],
        "location": ["Remote", "NY", "SF"],
        "experience_level": ["Mid", "Senior", "Junior"],
        "skills_list": [
            ["python", "django", "sql"],
            ["javascript", "react", "css"],
            ["python", "machine learning", "pandas"]
        ]
    }
    jobs_df = pd.DataFrame(data)
    
    # Test Case 1: Python Developer
    print("\nTest Case 1: Skills = 'python, sql'")
    matches = recommend_jobs_for_candidate(jobs_df, "python, sql", top_n=3)
    for m in matches:
        print(f"- {m.job_title} (Score: {m.match_score:.2f})")
        print(f"  Overlap: {m.overlap_skills}")
        print(f"  Missing: {m.missing_skills}")
        
    # Test Case 2: React Developer
    print("\nTest Case 2: Skills = 'react, javascript'")
    matches = recommend_jobs_for_candidate(jobs_df, "react, javascript", top_n=3)
    for m in matches:
        print(f"- {m.job_title} (Score: {m.match_score:.2f})")
        print(f"  Overlap: {m.overlap_skills}")
        print(f"  Missing: {m.missing_skills}")

    # Test Case 3: No Match
    print("\nTest Case 3: Skills = 'java, spring'")
    matches = recommend_jobs_for_candidate(jobs_df, "java, spring", top_n=3)
    if not matches:
        print("No matches found (Correct).")
    else:
        print(f"Unexpected matches: {matches}")

if __name__ == "__main__":
    test_recommender()
