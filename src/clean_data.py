import pandas as pd

def clean_metadata(df):
    df = df.copy()
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df = df[(df['year'] >= 2019) & (df['year'] <= 2023)]
    df['title'] = df['title'].fillna('')
    df['abstract_word_count'] = df['abstract'].fillna('').astype(str).apply(lambda x: len(x.split()))
    return df