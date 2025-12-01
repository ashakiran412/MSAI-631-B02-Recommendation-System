# Job Recommendation System – Skill-Gap Aware Prototype

A transparent, skill-based job recommendation prototype developed for the **MSAI-631 (AI/HCI)** course. This system matches candidates to job postings based on skill overlap, providing explainable results and adhering to Responsible AI principles.

## Features

- **Skill-Based Matching**: Ranks jobs based on the overlap between user skills and job requirements.
- **Skill-Gap Analysis**: Explicitly visualizes matched skills versus missing requirements for every recommendation.
- **User Controls**: Filter results by location, experience level, minimum match score, and number of recommendations.
- **Responsible AI Focus**: Includes a dedicated transparency panel explaining data usage and system limitations.

## Project Structure

- `src/data_loading`: Modules for loading and validating the synthetic job dataset.
- `src/recommender`: Core logic for skill parsing, matching, and scoring.
- `src/ui`: Streamlit application code for the interactive user interface.
- `data`: Contains the synthetic dataset (`sample_jobs.csv`).

## Setup & Installation

**Prerequisites**: Python 3.10 or later.

1.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

Launch the Streamlit application:

```bash
streamlit run src/ui/app.py
```

The app will load the default dataset from `data/sample_jobs.csv`.

## How It Works

The system uses a transparent, deterministic approach to rank jobs:

1.  **Input**: The user enters their skills and sets preference filters.
2.  **Matching**: The system compares user skills against the required skills for each job.
3.  **Scoring**: Jobs are ranked by a "Match Score" calculated from the percentage of required skills the user possesses.
4.  **Explanation**: For every job, the system displays exactly which skills matched and which are missing, avoiding "black box" recommendations.

## Responsible AI & HCI Considerations

This prototype was designed with Human-Centered AI principles in mind:

- **No Sensitive Attributes**: Recommendations are based *only* on skills and job requirements. No personal data like age, gender, or race is used.
- **Transparent Scoring**: The matching logic is simple and fully explainable (skill overlap). Users can see exactly why a job was recommended.
- **User Control**: The system acts as a tool to assist decision-making, not replace it. Users can adjust filters and thresholds to explore different outcomes.
- **Data Limitations**: The system uses a small, synthetic dataset for educational purposes. It does not reflect real-time market data.

## Limitations & Future Work

- **Dataset**: The current dataset is synthetic and limited in size.
- **Matching Logic**: Relies on exact or partial string matching. Future iterations could incorporate semantic search (embeddings) to handle synonyms and related skills.
- **Integration**: This is a standalone prototype and is not connected to live Applicant Tracking Systems (ATS).

## License / Educational Use

This project was created for educational purposes as part of the MSAI-631 course. The author reserves the right to choose a license for future distribution.
