# Frameworks_Assignment: CORD-19 Research Paper Analyzer

A data analysis and visualization dashboard built with **Python**, **Pandas**, and **Streamlit** to explore trends in scientific research on COVID-19 from the **CORD-19 dataset**.

🔍 **What it does**:  
Analyzes publication trends over time, top journals, and common topics in paper titles using real-world research metadata.

🌐 **Built with**:
- Python 3.7+
- `pandas` – Data manipulation
- `matplotlib` – Visualization
- `streamlit` – Interactive web app

---

## 🚨 Important Note About Dataset

The full CORD-19 dataset is very large (~1.5 GB+), and **GitHub does not allow files larger than 100 MB**.

❌ Therefore, `data/metadata.csv` is **not included** in this repository.


### 🔽 How to Download the Dataset

1. Go to: [https://pages.semanticscholar.org/coronavirus-research](https://pages.semanticscholar.org/coronavirus-research)
2. Click **"Download All Metadata"** or find the latest CORD-19 release.
3. Extract and place `metadata.csv` into:

Frameworks_Assignment/data/metadata.csv


## ▶️ How to Run the Project

### 1. Clone the repo
```bash
git clone https://github.com/Jess-neemo/Frameworks_Assignment.git
cd Frameworks_Assignment


2. Install dependencies
It's best to use a virtual environment:

python -m venv venv
venv\Scripts\activate       

pip install -r requirements.txt

3. Add the dataset
Place metadata.csv in the data/ folder as shown above.

4. Launch the app

streamlit run app.py

Open your browser at: http://localhost:8501

📂 Project Structure

Frameworks_Assignment/
├── app.py                  
├── requirements.txt        
├── README.md               
├── .gitignore              
├── src/
│   ├── load_data.py        
│   ├── clean_data.py       
│   └── analyze_data.py     
└── data/
    └── metadata.csv        


📊 Features
✅ Publication trends by year (2019–2023)
✅ Top publishing journals (e.g., The Lancet, JAMA)
✅ Word frequency analysis of paper titles
✅ Responsive dashboard with interactive widgets
🧑‍💻 Learning Objectives Achieved

This project demonstrates:
Loading and exploring real-world datasets
Basic data cleaning with Pandas
Creating visualizations
Building an interactive web app with Streamlit
Using Git/GitHub responsibly (excluding large files    