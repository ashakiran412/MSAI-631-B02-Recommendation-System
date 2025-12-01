import streamlit as st
import sys
from pathlib import Path
import pandas as pd

# Add project root to python path to allow imports
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.data_loading.jobs_loader import load_jobs, add_parsed_skills_column
from src.recommender.similarity_model import recommend_jobs_for_candidate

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
    
    st.sidebar.markdown("---")
    st.sidebar.header("Filters & Configuration")
    
    top_n = st.sidebar.slider("Maximum number of recommended jobs", min_value=1, max_value=20, value=5)
    
    # Get unique locations and experience levels for filters
    unique_locations = sorted(jobs_df["location"].dropna().unique().tolist())
    unique_experience = sorted(jobs_df["experience_level"].dropna().unique().tolist())
    
    selected_locations = st.sidebar.multiselect("Preferred locations", unique_locations)
    selected_experience = st.sidebar.multiselect("Experience levels", unique_experience)
    
    min_match_score_pct = st.sidebar.slider("Minimum match score (%)", 0, 100, 20)
    min_match_score = min_match_score_pct / 100.0
    
    if st.sidebar.button("Find Jobs"):
        if not skills.strip():
            st.warning("Please enter at least one skill.")
        else:
            recommendations = recommend_jobs_for_candidate(
                jobs_df=jobs_df,
                candidate_skills_raw=skills,
                top_n=top_n,
                allowed_locations=selected_locations if selected_locations else None,
                allowed_experience_levels=selected_experience if selected_experience else None,
                min_match_score=min_match_score
            )
            
            if not recommendations:
                st.warning("No suitable jobs found for the given skills and filters.")
            else:
                st.subheader("Recommended Jobs")
                for job in recommendations:
                    with st.container():
                        st.markdown(f"### {job.job_title}")
                        st.markdown(f"**{job.company}** | {job.location} | {job.experience_level}")
                        st.markdown(f"**Match Score:** {job.match_score * 100:.1f}%")
                        
                        with st.expander("Skill Match Details"):
                            if job.overlap_skills:
                                st.success(f"**You match these skills:** {', '.join(job.overlap_skills)}")
                            else:
                                st.info("No direct skill overlaps.")
                                
                            if job.missing_skills:
                                st.warning(f"**To strengthen your fit, consider learning:** {', '.join(job.missing_skills)}")
                            else:
                                st.success("You match all listed skills!")
                        st.divider()

    # Responsible AI / HCI Info Panel
    st.markdown("---")
    with st.expander("About this recommendation system"):
        st.markdown("""
        - This prototype uses **only your skills** and job attributes (title, skills, location, experience level) to rank jobs.
        - It does **not** use sensitive attributes such as age, gender, race, or personal identifiers.
        - Recommendations are computed using a simple, transparent skill-overlap score — not a black-box model.
        - The dataset is small and synthetic, so results may not generalize to real labor markets.
        - This tool is intended as a learning aid and decision support; **you remain in control** of any career decisions.
        """)

if __name__ == "__main__":
    main()
