import streamlit as st
import sys
from pathlib import Path
import pandas as pd

# Add project root to python path to allow imports
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.config import PROJECT_ROOT
from src.data_loading.jobs_loader import load_jobs, add_parsed_skills_column

def main():
    st.title("FairMatch Skill-Gap Job Recommender")
    st.write("Welcome to the FairMatch Job Recommender System.")
    
    # Load and display data
    try:
        jobs_df = load_jobs()
        jobs_df = add_parsed_skills_column(jobs_df)
        
        st.success(f"Loaded {len(jobs_df)} jobs from the dataset.")
        
        with st.expander("View Job Dataset Preview", expanded=True):
            st.dataframe(
                jobs_df[["job_title", "company", "location", "experience_level", "skills"]].head(),
                use_container_width=True
            )
            
    except Exception as e:
        st.error(f"Error loading job data: {e}")
    
    st.sidebar.header("Candidate Profile")
    skills = st.sidebar.text_area("Enter your skills (comma-separated)")
    
    if st.sidebar.button("Find Jobs"):
        st.write(f"Searching for jobs matching: {skills}")
        st.info("Recommendation engine not yet implemented.")

if __name__ == "__main__":
    main()
