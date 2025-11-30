# FairMatch Skill-Gap Job Recommender

## Overview
FairMatch is a content-based recommender system designed to match candidates to jobs based on skills. It provides a "Skill-Gap Coach" feature that explains recommendations by highlighting matching skills and identifying missing skills to learn.

## Architecture
The project follows a modular architecture:
- **`data/`**: Stores raw and processed datasets.
- **`src/`**: Contains the source code.
    - **`config.py`**: Configuration settings.
    - **`data_loading/`**: Utilities for loading and cleaning data.
    - **`recommender/`**: The core recommendation engine (TF-IDF + Cosine Similarity).
    - **`ui/`**: The Streamlit application.
- **`tests/`**: Unit tests.

## Setup Instructions

### Prerequisites
- Python 3.10+
- `pip`

### Installation
1.  Clone the repository.
2.  Create a virtual environment:
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Running the App
```bash
streamlit run src/ui/app.py
```
