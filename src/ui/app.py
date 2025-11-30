import streamlit as st
import sys
from pathlib import Path

# Add project root to python path to allow imports
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.config import PROJECT_ROOT

def main():
    st.title("FairMatch Skill-Gap Job Recommender")
    st.write("Welcome to the FairMatch Job Recommender System.")
    
    st.sidebar.header("Candidate Profile")
    skills = st.sidebar.text_area("Enter your skills (comma-separated)")
    
    if st.sidebar.button("Find Jobs"):
        st.write(f"Searching for jobs matching: {skills}")
        st.info("Recommendation engine not yet implemented.")

if __name__ == "__main__":
    main()
