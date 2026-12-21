# Resume Screening System | Machine Learning Task 3

**Future Interns – Machine Learning Internship 2026**

## Project Overview

The Resume Screening System is a machine learning project that analyzes candidate resumes and compares them with a given job description using Natural Language Processing (NLP) and TF-IDF-based cosine similarity.

It automatically calculates matching scores, ranks candidates, extracts skills, and identifies missing skills.

## Objectives

- Automate resume matching with job descriptions.
- Extract relevant technical skills.
- Calculate candidate matching scores.
- Rank candidates based on textual similarity.
- Identify missing skills.
- Visualize candidate analysis through graphs.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Cosine Similarity

## Project Structure

```text
RESUME-SCREENING-SYSTEM/
│
├── data/
├── outputs/
│   ├── candidate_ranking.csv
│   ├── candidate_ranking.png
│   ├── skill_analysis.png
│   └── score_distribution.png
│
├── main.py
├── requirements.txt
└── README.md
```

## Methodology

1. Resume Data Collection – Prepare sample candidate resume data.
2. Text Preprocessing – Clean and normalize text.
3. Feature Extraction – Convert text into numerical features using TF-IDF.
4. Similarity Calculation – Compare resumes with job descriptions using cosine similarity.
5. Skill Extraction – Identify technical skills from candidate resumes.
6. Candidate Ranking – Rank candidates based on matching scores.
7. Data Visualization – Generate graphs for candidate and skill analysis.

## Results and Visualizations

The project generates three visualizations:

- Candidate Resume Matching Scores
- Candidate Skill Distribution
- Resume Match Score Distribution

It also exports candidate rankings and skill analysis into a CSV file.

## How to Run

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Run the project**

```bash
python main.py
```

## Key Learning Outcomes

- Practical implementation of NLP techniques.
- Understanding TF-IDF and cosine similarity.
- Text preprocessing and feature extraction.
- Machine learning-based text matching.
- Data visualization using Python.

## Limitations

This prototype uses sample resume data and basic keyword-based skill extraction. Similarity scores indicate textual overlap and should not be treated as measures of a candidate's overall ability or suitability.

## Internship

**Organization:** Future Interns  
**Program:** Machine Learning Internship  
**Task:** Task 3 – Resume Screening System  
**Year:** 2026

---

*Developed as part of the Future Interns Machine Learning Internship 2026.*