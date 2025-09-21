# src/analyze_data.py

from collections import Counter
import re

def get_papers_by_year(df):
    """
    Returns count of papers published each year.
    Used to visualize research trends over time.
    """
    return df['year'].value_counts().sort_index()

def get_top_journals(df, n=10):
    """
    Returns the top n journals by number of publications.
    Excludes empty journal names.
    """
    journal_counts = df['journal'].value_counts()
    return journal_counts[journal_counts.index != ''].head(n)

def get_frequent_title_words(df, n_common=20):
    """
    Extracts and counts frequent words from paper titles.
    Filters to words with 4+ letters to focus on meaningful terms.
    """
    all_titles = ' '.join(df['title']).lower()
    words = re.findall(r'\b[a-zA-Z]{4,}\b', all_titles)  # Only meaningful words
    return Counter(words).most_common(n_common)