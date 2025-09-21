"""
CORD-19 Research Paper Analyzer
A Streamlit app to explore trends in COVID-19 scientific publications.
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# Import local modules
try:
    from src.load_data import load_metadata
    from src.clean_data import clean_metadata
    from src.analyze_data import get_papers_by_year, get_top_journals, get_frequent_title_words
except ImportError as e:
    st.error(f"Error importing modules: {e}")
    st.info("Make sure the 'src' folder with 'load_data.py', 'clean_data.py', and 'analyze_data.py' exists.")
    st.stop()

# Page config
st.set_page_config(page_title="CORD-19 Explorer", layout="wide")

# Title
st.title("🔬 CORD-19 Research Paper Analyzer")
st.markdown("""
Exploring trends in **COVID-19 scientific research papers** from the CORD-19 dataset.
""")

# Sidebar
st.sidebar.header("⚙️ Configuration")
SAMPLE_SIZE = st.sidebar.slider("Sample Size", 5000, 50000, 10000)
SHOW_RAW_DATA = st.sidebar.checkbox("Show sample of data")

# Check if data file exists
DATA_PATH = "data/metadata.csv"
if not os.path.exists(DATA_PATH):
    st.error(f"❌ Data file not found: `{DATA_PATH}`")
    st.markdown("""
    ### 📥 How to Fix This:
    1. Download `metadata.csv` from:  
       🔗 [https://pages.semanticscholar.org/coronavirus-research](https://pages.semanticscholar.org/coronavirus-research)
    2. Create a folder called `data/`
    3. Place `metadata.csv` inside it
    """)
    st.stop()

# Load and clean data
with st.spinner("🔄 Loading and cleaning data..."):
    try:
        df_raw = load_metadata(DATA_PATH, nrows=SAMPLE_SIZE)
        df_clean = clean_metadata(df_raw)
        st.success(f"✅ Successfully loaded and cleaned {len(df_clean)} papers (from {len(df_raw)} raw entries).")
    except Exception as e:
        st.error(f"❌ Failed to load or clean data: {e}")
        st.stop()

# Create tabs
tab1, tab2, tab3 = st.tabs(["📊 Overview", "📈 Visualizations", "🔤 Word Cloud"])

# ===========================
# TAB 1: Overview
# ===========================
with tab1:
    st.header("Dataset Overview")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Papers Analyzed", len(df_clean))
    with col2:
        years = df_clean['year'].dropna().astype(int)
        if len(years) > 0:
            st.metric("Publication Range", f"{int(years.min())} – {int(years.max())}")
        else:
            st.metric("Publication Range", "N/A")

    st.markdown("---")
    st.subheader("Key Fields")
    st.markdown("""
    - **Title**: Research paper title  
    - **Abstract**: Summary of findings  
    - **Journal**: Where it was published  
    - **Year**: Extracted from publication date  
    """)

    if SHOW_RAW_DATA:
        st.markdown("---")
        st.subheader("Sample of Raw Data")
        st.dataframe(df_clean[['title', 'authors', 'journal', 'year']].head(10))

# ===========================
# TAB 2: Visualizations
# ===========================
with tab2:
    st.header("📊 Key Trends in Publications")

    col1, col2 = st.columns(2)

    # Publication by Year
    with col1:
        st.subheader("Papers Published by Year")
        year_counts = get_papers_by_year(df_clean)
        fig1, ax1 = plt.subplots()
        ax1.bar(year_counts.index, year_counts.values, color='seagreen')
        ax1.set_title("Research Output Over Time")
        ax1.set_xlabel("Year")
        ax1.set_ylabel("Number of Papers")
        st.pyplot(fig1)

    # Top Journals
    with col2:
        st.subheader("Top Publishing Journals")
        top_journals = get_top_journals(df_clean, n=8)
        fig2, ax2 = plt.subplots(figsize=(6, 5))
        top_journals.plot(kind='barh', ax=ax2, color='coral', edgecolor='black')
        ax2.set_title("Journals Leading Research")
        ax2.set_xlabel("Paper Count")
        plt.tight_layout()
        st.pyplot(fig2)

# ===========================
# TAB 3: Word Cloud
# ===========================
with tab3:
    st.header("🔤 What Were Researchers Talking About?")

    st.markdown("""
    The word cloud below shows the most frequent terms in paper titles — revealing key themes like:
    *virus*, *infection*, *patients*, *disease*, and *health*.
    """)

    try:
        from wordcloud import WordCloud

        # Combine all titles
        all_titles = ' '.join(df_clean['title'].fillna('')).lower()

        # Filter out short words and common noise
        words = [
            w for w in all_titles.split()
            if len(w) > 3 and w not in {'with', 'that', 'study', 'from', 'were', 'have'}
        ]
        text = ' '.join(words)

        if not text.strip():
            st.warning("Not enough text to generate word cloud.")
        else:
            # Generate word cloud
            wc = WordCloud(
                width=800,
                height=400,
                background_color='white',
                max_words=150,
                relative_scaling=0.5,
                colormap='viridis'
            ).generate(text)

            # Plot
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.imshow(wc, interpolation='bilinear')
            ax.axis('off')
            st.pyplot(fig)

    except ImportError:
        st.warning("""
        The `wordcloud` library is not installed.  
        Install it using:  
        ```bash
        pip install wordcloud
        ```
        """)

# Footer
st.markdown("---")
st.markdown("📌 **Note**: Large files like `metadata.csv` (>100MB) are not allowed on GitHub. See README for download instructions.")