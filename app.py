import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Import local modules
from src.load_data import load_metadata
from src.clean_data import clean_metadata
from src.analyze_data import get_papers_by_year, get_top_journals, get_frequent_title_words

# Page setup
st.set_page_config(page_title="CORD-19 Explorer", page_icon="🔬")
st.title("🔬 CORD-19 Research Paper Analyzer")

# Sidebar
st.sidebar.header("⚙️ Settings")
sample_size = st.sidebar.slider("Sample Size", 5000, 50000, 10000)
show_raw = st.sidebar.checkbox("Show raw data sample")

# Load data
with st.spinner("Loading data..."):
    df_raw = load_metadata('data/metadata.csv', nrows=sample_size)
    df_clean = clean_metadata(df_raw)

st.success(f"Loaded {len(df_clean)} papers from 2019–2023.")

# Tabs
tab1, tab2, tab3 = st.tabs(["📊 Overview", "📈 Visualizations", "🔤 Word Trends"])

with tab1:
    st.header("Dataset Overview")
    st.write(f"Total Papers: {len(df_clean)}")
    st.write("Fields: Title, Abstract, Journal, Authors, Publication Date")
    if show_raw:
        st.dataframe(df_clean[['title', 'journal', 'year']].head(10))

with tab2:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Papers by Year")
        year_counts = get_papers_by_year(df_clean)
        fig, ax = plt.subplots()
        ax.bar(year_counts.index, year_counts.values, color='green')
        ax.set_title("Publications Over Time")
        st.pyplot(fig)

    with col2:
        st.subheader("Top Journals")
        top_journals = get_top_journals(df_clean)
        fig, ax = plt.subplots(figsize=(6, 5))
        top_journals.plot(kind='barh', ax=ax, color='coral')
        ax.set_title("Top Publishing Journals")
        plt.tight_layout()
        st.pyplot(fig)

with tab3:
    st.subheader("Common Words in Titles")
    words = get_frequent_title_words(df_clean)
    for word, freq in words[:15]:
        st.markdown(f"- `{word}` → **{freq}** times")