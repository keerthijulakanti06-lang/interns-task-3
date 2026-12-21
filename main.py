
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Create output folder
os.makedirs("outputs", exist_ok=True)

# Sample resume dataset
data = {
    "Candidate": [
        "Candidate A",
        "Candidate B",
        "Candidate C",
        "Candidate D",
        "Candidate E",
        "Candidate F"
    ],
    "Resume": [
        "Python machine learning data science pandas numpy SQL",
        "Python Java HTML CSS JavaScript web development",
        "Machine learning deep learning Python TensorFlow AI",
        "Data analysis SQL Excel Python statistics",
        "Python NLP machine learning scikit learn data science",
        "Java C++ database management software development"
    ]
}

df = pd.DataFrame(data)

# Job description
job_description = """
Python machine learning data science pandas numpy
SQL artificial intelligence scikit learn
"""

# Text preprocessing
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

df["Cleaned_Resume"] = df["Resume"].apply(clean_text)
job_description = clean_text(job_description)

# TF-IDF vectorization
vectorizer = TfidfVectorizer(stop_words="english")

all_text = df["Cleaned_Resume"].tolist() + [job_description]

tfidf_matrix = vectorizer.fit_transform(all_text)

# Calculate similarity
job_vector = tfidf_matrix[-1]
resume_vectors = tfidf_matrix[:-1]

scores = cosine_similarity(resume_vectors, job_vector).flatten()

df["Match_Score"] = np.round(scores * 100, 2)

# Extract skills
skills = [
    "python", "machine learning", "deep learning",
    "data science", "pandas", "numpy", "sql",
    "java", "html", "css", "javascript",
    "tensorflow", "nlp", "excel",
    "scikit learn", "statistics"
]

def extract_skills(text):
    text = text.lower()
    return [skill for skill in skills if skill in text]

df["Extracted_Skills"] = df["Resume"].apply(extract_skills)

required_skills = extract_skills(job_description)

df["Missing_Skills"] = df["Resume"].apply(
    lambda x: [skill for skill in required_skills
               if skill not in extract_skills(x)]
)

# Rank candidates
df = df.sort_values(by="Match_Score", ascending=False)
df["Rank"] = range(1, len(df) + 1)

# Display results
print("\n===== RESUME SCREENING SYSTEM =====")
print("\nJob Description:")
print(job_description)

print("\n===== CANDIDATE RANKING =====")
print(df[["Rank", "Candidate", "Match_Score"]].to_string(index=False))

print("\n===== SKILL ANALYSIS =====")
for _, row in df.iterrows():
    print("\n", row["Candidate"])
    print("Matched Skills:", row["Extracted_Skills"])
    print("Missing Skills:", row["Missing_Skills"])

# Save results
df.to_csv("outputs/candidate_ranking.csv", index=False)

# Graph 1: Candidate ranking
plt.figure(figsize=(10, 6))
plt.bar(df["Candidate"], df["Match_Score"])
plt.title("Candidate Resume Matching Scores")
plt.xlabel("Candidates")
plt.ylabel("Match Score (%)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("outputs/candidate_ranking.png")
plt.close()

# Graph 2: Skill frequency
skill_counts = {}

for candidate_skills in df["Extracted_Skills"]:
    for skill in candidate_skills:
        skill_counts[skill] = skill_counts.get(skill, 0) + 1

plt.figure(figsize=(10, 6))
plt.bar(skill_counts.keys(), skill_counts.values())
plt.title("Candidate Skill Distribution")
plt.xlabel("Skills")
plt.ylabel("Number of Candidates")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/skill_analysis.png")
plt.close()

# Graph 3: Match score distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Match_Score"], bins=5, edgecolor="black")
plt.title("Resume Match Score Distribution")
plt.xlabel("Match Score (%)")
plt.ylabel("Number of Candidates")
plt.tight_layout()
plt.savefig("outputs/score_distribution.png")
plt.close()

print("\nProject completed successfully!")
print("Results saved in outputs folder.")
