import pandas as pd
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class JobMatch:
    job_id: str
    job_title: str
    company: str
    location: str
    experience_level: str
    match_score: float
    overlap_skills: List[str]
    missing_skills: List[str]

def parse_candidate_skills(raw_skills: str) -> List[str]:
    """
    Parses a comma-separated string of skills into a list of lowercase, stripped tokens.
    """
    if not raw_skills or not isinstance(raw_skills, str):
        return []
    
    # Split by comma, strip whitespace, lowercase, and filter out empty strings
    return [skill.strip().lower() for skill in raw_skills.split(',') if skill.strip()]

def compute_match_score(
    candidate_skills: List[str],
    job_skills: List[str],
) -> Tuple[float, List[str], List[str]]:
    """
    Computes the match score between candidate skills and job skills.
    Returns (match_score, overlap_skills, missing_skills).
    """
    candidate_set = set(candidate_skills)
    job_set = set(job_skills)
    
    if not job_set:
        return 0.0, [], []
    
    overlap = candidate_set.intersection(job_set)
    missing = job_set - candidate_set
    
    overlap_skills = sorted(list(overlap))
    missing_skills = sorted(list(missing))
    
    overlap_count = len(overlap)
    coverage = overlap_count / len(job_set)
    
    # Match score formula: coverage * 0.7 + (overlap_count > 0) * 0.3
    # This gives a base score for having any match, plus points for coverage.
    match_score = coverage * 0.7 + (1.0 if overlap_count > 0 else 0.0) * 0.3
    
    return match_score, overlap_skills, missing_skills

def recommend_jobs_for_candidate(
    jobs_df: pd.DataFrame,
    candidate_skills_raw: str,
    top_n: int = 5,
    allowed_locations: List[str] | None = None,
    allowed_experience_levels: List[str] | None = None,
    min_match_score: float = 0.0,
) -> List[JobMatch]:
    """
    Recommends jobs based on skill match and optional filters.
    """
    candidate_skills = parse_candidate_skills(candidate_skills_raw)
    
    if not candidate_skills:
        return []
    
    matches = []
    
    # Ensure skills_list exists
    if 'skills_list' not in jobs_df.columns:
        # Fallback or error? Assuming it exists as per requirements.
        # If it doesn't, we might want to log a warning or return empty.
        # For now, we'll assume the caller ensures it exists or we skip.
        return []

    for _, row in jobs_df.iterrows():
        # 1. Filter by Location
        job_location = str(row.get('location', ''))
        if allowed_locations and job_location not in allowed_locations:
            continue

        # 2. Filter by Experience Level
        job_experience = str(row.get('experience_level', ''))
        if allowed_experience_levels and job_experience not in allowed_experience_levels:
            continue

        # Handle potential missing or malformed data safely
        job_skills = row.get('skills_list', [])
        if not isinstance(job_skills, list):
            job_skills = []
            
        score, overlap, missing = compute_match_score(candidate_skills, job_skills)
        
        # 3. Filter by Minimum Match Score
        if score < min_match_score:
            continue

        if score > 0:
            matches.append(JobMatch(
                job_id=str(row.get('job_id', '')), # Ensure string
                job_title=str(row.get('job_title', 'Unknown Title')),
                company=str(row.get('company', 'Unknown Company')),
                location=job_location,
                experience_level=job_experience,
                match_score=score,
                overlap_skills=overlap,
                missing_skills=missing
            ))
    
    # Sort by match_score descending
    matches.sort(key=lambda x: x.match_score, reverse=True)
    
    return matches[:top_n]
