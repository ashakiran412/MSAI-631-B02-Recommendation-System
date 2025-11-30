"""
Module for loading and processing job data.
"""
import pandas as pd
from pathlib import Path
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Job:
    """
    Represents a single job posting.
    """
    job_id: str
    job_title: str
    company: str
    location: str
    experience_level: str
    employment_type: str
    skills: str
    description: str
    remote_allowed: bool

def get_data_path() -> Path:
    """
    Returns the path to the data directory relative to the project root.
    """
    # Assuming this file is in src/data_loading/
    # Project root is ../../ from here
    current_file = Path(__file__).resolve()
    project_root = current_file.parent.parent.parent
    return project_root / "data"

def parse_skills(skills_str: str) -> List[str]:
    """
    Splits a comma-separated skills string into a list of clean lowercase skill tokens.
    """
    if not isinstance(skills_str, str):
        return []
    return [skill.strip().lower() for skill in skills_str.split(",") if skill.strip()]

def add_parsed_skills_column(df: pd.DataFrame, col_name: str = "skills") -> pd.DataFrame:
    """
    Adds a new column 'skills_list' containing the parsed list of skills for each job.
    """
    if col_name not in df.columns:
        return df
    
    df["skills_list"] = df[col_name].apply(parse_skills)
    return df

def load_jobs(csv_filename: str = "sample_jobs.csv") -> pd.DataFrame:
    """
    Loads the CSV into a pandas.DataFrame with normalization and cleaning.
    """
    data_path = get_data_path()
    file_path = data_path / csv_filename
    
    if not file_path.exists():
        raise FileNotFoundError(f"Job data file not found at: {file_path}")
        
    df = pd.read_csv(file_path)
    
    # Normalize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    
    # Ensure required columns exist
    required_cols = ["job_title", "skills"]
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")
            
    # Drop rows with missing essential data
    df = df.dropna(subset=required_cols)
    
    # Clean skills column (strip whitespace)
    df["skills"] = df["skills"].astype(str).str.strip()
    
    return df
