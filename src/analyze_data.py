from collections import Counter
import re

def get_papers_by_year(df):
    return df['year'].value_counts().sort_index()

def get_top_journals(df, n=10):
    journals = df['journal'].value_counts()
    return journals[journals.index != ''].head(n)

def get_frequent_title_words(df, n=20):
    all_titles = ' '.join(df['title']).lower()
    words = re.findall(r'\b[a-zA-Z]{4,}\b', all_titles)
    return Counter(words).most_common(n)