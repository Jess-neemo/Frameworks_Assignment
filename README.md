# Frameworks_Assignment: CORD-19 Research Paper Analyzer

![Python](https://img.shields.io/badge/Python-3.7%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-orange)
![Pandas](https://img.shields.io/badge/Data-Pandas-green)

A data science project that analyzes the **CORD-19 dataset** — a collection of scientific papers on COVID-19 — using **Python**, **Pandas**, and **Streamlit**. The goal is to explore publication trends, top journals, and key research themes during the pandemic.

🔍 **Interactive Dashboard**: Built with Streamlit to visualize insights in real time.  
📁 **Modular Code**: Clean separation of data loading, cleaning, analysis, and visualization.  
📘 **Beginner-Friendly**: Designed as part of a Python frameworks learning assignment.

---

## 🚨 Important: Dataset Not Included (Too Large)

The full `metadata.csv` file is over **1.5 GB**, which exceeds **GitHub’s 100 MB limit** for files.

❌ Therefore, it **cannot be uploaded** directly to this repository.

✅ But you can easily download it from a trusted source:

### 🔽 How to Download the Dataset

1. Go to: [https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge]
2. Click **"Download All Metadata"** (ZIP file ~1.5 GB)
3. Extract the contents and locate `metadata.csv`
4. Place it in your local project under:
Frameworks_Assignment/data/metadata.csv

2. Install Dependencies
It's best to use a virtual environment:
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate

# Install required packages
pip install -r requirements.txt

If wordcloud fails, install it manually:
pip install wordcloud

3. Add the Dataset
Follow the steps above to place metadata.csv in the data/ folder.

4. Launch the Streamlit App
streamlit run app.py

👉 Open your browser at: http://localhost:8501

You’ll see an interactive dashboard with three tabs:

📊 Overview: Basic stats and sample data
📈 Visualizations: Publications over time and top journals
🔤 Word Cloud: Common terms in paper titles

📂 Project Structure
Frameworks_Assignment/
├── app.py                  # Main Streamlit dashboard
├── requirements.txt        # List of Python dependencies
├── README.md               # This file
├── .gitignore              # Excludes large files and system folders
├── data/
│   └── metadata.csv        # add after downloading
└── src/
    ├── load_data.py        # Loads CSV with error handling
    ├── clean_data.py       # Cleans dates, extracts year, handles missing values
    └── analyze_data.py     # Functions for counts, top journals, word frequency


📊 Key Findings
After analyzing a sample of 10,000+ papers:

📈 Research output exploded in 2020, peaking in 2021, showing rapid global response.
🏆 Top publishing journals included The Lancet, JAMA, and BMJ — major medical publishers.
🔤 Most frequent words in titles: virus, infection, patients, disease, covid, health, study.
🌐 Themes reflect focus on virology, public health, treatment, and epidemiology.
This demonstrates how data analysis can uncover real-world patterns in scientific behavior during a crisis.

💭 Reflection: Challenges & Learning
🛑 Challenges Faced
1. Large File Size: metadata.csv is ~1.5 GB → caused Git push failures (remote: error: File too large).
2. Git History Issues: Even after removing the file, old commits tried to upload it → had to reset repo history.
3. Word Cloud Dependency: wordcloud isn’t built-in → needed extra pip install.

✅ What I Learned
1. How to clean and analyze real-world datasets using pandas.
2. Building interactive web apps with Streamlit without frontend knowledge.
3. Importance of .gitignore and managing large files responsibly.
4. Modular coding: separating concerns improves readability and debugging.
5. Using alternative data sources when primary links fail.
6. Documenting assumptions and limitations clearly for others.

This project gave me hands-on experience across the full data science workflow:

Load → Clean → Analyze → Visualize → Share 

🧑‍💻 Author
Jess Neemo
Software Engineering Student | Passionate about Python, Data Analysis, and AI


🙌 Acknowledgments
Allen Institute for AI – Original creators of the CORD-19 dataset
Kaggle – Initially hosted the challenge
Streamlit – For making interactive dashboards accessible: https://streamlit.io