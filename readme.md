# 🤖 AI Resume Screening System
### Future Interns | Machine Learning Internship | Task 3

## 📌 Project Overview

The **AI Resume Screening System** is a Machine Learning and Natural Language Processing (NLP) project developed as part of Task 3 of the Future Interns Machine Learning Internship.

This project demonstrates an automated approach to resume screening by analyzing candidate information, comparing resumes with job requirements, calculating similarity scores, and ranking candidates based on their relevance.

Using **TF-IDF Vectorization and Cosine Similarity**, the system provides a structured way to evaluate and compare candidate profiles.

## 🎯 Project Objectives

- Automate the resume screening process.
- Analyze resume-related text data.
- Identify relevant candidate skills.
- Compare resumes with job descriptions.
- Calculate similarity scores.
- Rank candidates based on matching scores.
- Generate visual insights from screening results.

## 🛠️ Technologies & Libraries

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation |
| NumPy | Numerical computation |
| Scikit-learn | Machine Learning |
| NLTK | Natural Language Processing |
| TF-IDF | Text vectorization |
| Cosine Similarity | Resume matching |
| Matplotlib | Data visualization |

## ⚙️ Project Workflow

1. **Data Loading:** Load the available resume-related dataset.
2. **Data Preprocessing:** Clean and prepare text data.
3. **Text Vectorization:** Convert textual information into numerical features using TF-IDF.
4. **Similarity Calculation:** Apply Cosine Similarity to compare candidate profiles.
5. **Candidate Ranking:** Rank candidates according to their matching scores.
6. **Result Generation:** Export candidate ranking results into a CSV file.
7. **Visualization:** Generate graphical representations of the results.

## 📂 Repository Structure

```text
interns-task-3/
│
├── main.py
├── requirements.txt
├── candidate_ranking.csv
├── candidate_ranking.png
├── score_distribution.png
├── skill_analysis.png
└── README.md
```

## 📊 Project Results & Visualizations

### 1. Candidate Ranking

Displays the ranking of candidates based on their resume matching scores.

![Candidate Ranking](candidate_ranking.png)

### 2. Score Distribution

Visualizes the distribution of similarity scores across candidates.

![Score Distribution](score_distribution.png)

### 3. Skill Analysis

Presents an overview of candidate skill analysis.

![Skill Analysis](skill_analysis.png)

## 📁 Generated Outputs

| File | Description |
|---|---|
| `candidate_ranking.csv` | Candidate ranking results |
| `candidate_ranking.png` | Candidate ranking visualization |
| `score_distribution.png` | Similarity score distribution |
| `skill_analysis.png` | Skill analysis visualization |

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/keerthijulakanti06-lang/interns-task-3.git
```

### Step 2: Navigate to the Project Directory

```bash
cd interns-task-3
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Execute the Project

```bash
python main.py
```

## 🌟 Key Features

- NLP-based text processing.
- TF-IDF feature extraction.
- Cosine Similarity-based resume matching.
- Candidate ranking.
- Matching score analysis.
- Skill analysis.
- Automated CSV result generation.
- Graphical result visualization.

## 💡 Applications

- Recruitment assistance.
- Resume analysis.
- Candidate comparison.
- Skill matching.
- HR analytics.

## ⚠️ Limitations

- Results depend on the quality and structure of the available text data.
- Different descriptions of similar skills may affect matching.
- Similarity scores do not represent a complete evaluation of candidates.
- Human review is necessary before making recruitment decisions.

## 🔮 Future Enhancements

- PDF and DOCX resume parsing.
- Advanced semantic matching.
- Interactive web-based dashboard.
- Improved skill extraction.
- Multiple job description comparisons.
- Enhanced candidate analytics.

## 👩‍💻 Developer

**Julakanti Srisai Keerthana**

B.Tech – Computer Science and Engineering (AI & ML)  
MNR University

## 🏢 Internship Details

- **Organization:** Future Interns
- **Domain:** Machine Learning
- **Task Number:** Task 3
- **Project:** AI Resume Screening System

## 📌 Conclusion

This project demonstrates the practical application of Machine Learning and Natural Language Processing in recruitment-related tasks.

By combining text preprocessing, TF-IDF vectorization, Cosine Similarity, candidate ranking, and visualization, the project provides a structured approach to resume screening and candidate analysis.

---

⭐ If you find this project interesting, consider giving this repository a star!

**#FutureInterns #MachineLearning #ArtificialIntelligence #Python #NLP #ResumeScreening #DataScience**
