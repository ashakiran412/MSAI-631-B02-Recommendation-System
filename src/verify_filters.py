import sys
from pathlib import Path
import pandas as pd

# Add project root to python path
sys.path.append(str(Path(__file__).parent.parent))

from src.recommender.similarity_model import recommend_jobs_for_candidate

def test_filters():
    # Create dummy data
    data = {
        "job_id": ["1", "2", "3", "4"],
        "job_title": ["Data Scientist", "Software Engineer", "Product Manager", "Junior Dev"],
        "company": ["A", "B", "C", "D"],
        "location": ["New York", "San Francisco", "New York", "Remote"],
        "experience_level": ["Senior", "Mid", "Senior", "Entry"],
        "skills_list": [
            ["python", "pandas"],
            ["python", "java"],
            ["management", "agile"],
            ["python"]
        ]
    }
    df = pd.DataFrame(data)
    
    candidate_skills = "python, pandas"
    
    print("--- Test 1: No Filters ---")
    matches = recommend_jobs_for_candidate(df, candidate_skills)
    print(f"Found {len(matches)} matches (Expected 3: 1, 2, 4)")
    for m in matches:
        print(f"- {m.job_title} ({m.location}, {m.experience_level}) Score: {m.match_score:.2f}")
        
    print("\n--- Test 2: Location Filter (New York) ---")
    matches = recommend_jobs_for_candidate(df, candidate_skills, allowed_locations=["New York"])
    print(f"Found {len(matches)} matches (Expected 1: Data Scientist)")
    for m in matches:
        print(f"- {m.job_title} ({m.location})")
        assert m.location == "New York"

    print("\n--- Test 3: Experience Filter (Entry) ---")
    matches = recommend_jobs_for_candidate(df, candidate_skills, allowed_experience_levels=["Entry"])
    print(f"Found {len(matches)} matches (Expected 1: Junior Dev)")
    for m in matches:
        print(f"- {m.job_title} ({m.experience_level})")
        assert m.experience_level == "Entry"

    print("\n--- Test 4: Min Match Score (0.8) ---")
    # Job 1 has perfect match (score ~1.0), Job 2 has partial (score ~0.65), Job 4 has partial (score ~0.65)
    matches = recommend_jobs_for_candidate(df, candidate_skills, min_match_score=0.8)
    print(f"Found {len(matches)} matches (Expected 1: Data Scientist)")
    for m in matches:
        print(f"- {m.job_title} Score: {m.match_score:.2f}")
        assert m.match_score >= 0.8

    print("\nAll tests passed!")

if __name__ == "__main__":
    test_filters()
