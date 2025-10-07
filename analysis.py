import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter
import re

print("Loading dataset...")
df = pd.read_csv('metadata.csv')
# Display basic information
print("\nFirst 5 rows of the dataset:")
print(df.head())
print("\nColumns in the dataset:")
print(df.columns)
print("\nDataFrame dimensions (rows, columns):")
print(df.shape)
print("\nData types:")
print(df.dtypes)
print("\nMissing values in each column:")
print(df.isnull().sum())
print("\nBasic statistics for numerical columns:")
print(df.describe())

# Part 2: Data Cleaning and Preparation
# Check percentage of missing values
print("\nPercentage of missing values:")
print((df.isnull().sum() / len(df)) * 100)

# Drop rows where critical columns (title, abstract) are missing
df_cleaned = df.dropna(subset=['title', 'abstract'])

# Fill missing 'journal' values with 'Unknown'
df_cleaned['journal'] = df_cleaned['journal'].fillna('Unknown')

# Convert publish_time to datetime and extract year
df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce')
df_cleaned['year'] = df_cleaned['publish_time'].dt.year

# Create a column for abstract word count
df_cleaned['abstract_word_count'] = df_cleaned['abstract'].apply(lambda x: len(str(x).split()) if pd.notnull(x) else 0)

# Verify cleaning
print("\nMissing values after cleaning:")
print(df_cleaned.isnull().sum())
print("\nFirst 5 rows with new columns:")
print(df_cleaned[['title', 'journal', 'year', 'abstract_word_count']].head())

# Save cleaned data for Streamlit app
df_cleaned.to_csv('metadata_cleaned.csv', index=False)
print("\nCleaned data saved to 'metadata_cleaned.csv'")

# Part 3: Data Analysis and Visualization
# Analysis: Count papers by year
year_counts = df_cleaned['year'].value_counts().sort_index()

# Analysis: Top 5 journals
top_journals = df_cleaned['journal'].value_counts().head(5)
print("\nNumber of publications by year:")
print(year_counts)
print("\nTop 5 journals:")
print(top_journals)

# Set style for visualizations
sns.set_style("whitegrid")

# Visualization 1: Bar chart of publications by year
plt.figure(figsize=(10, 6))
plt.bar(year_counts.index, year_counts.values, color='#1f77b4')
plt.title('Number of Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('publications_by_year.png')
plt.close()

# Visualization 2: Bar chart of top journals
plt.figure(figsize=(10, 6))
top_journals.plot(kind='bar', color='#ff7f0e')
plt.title('Top 5 Journals Publishing COVID-19 Research')
plt.xlabel('Journal')
plt.ylabel('Number of Papers')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('top_journals.png')
plt.close()

# Visualization 3: Word cloud of titles
title_text = ' '.join(df_cleaned['title'].dropna())
wordcloud = WordCloud(width=800, height=400, background_color='white',
                      stopwords={'and', 'the', 'of', 'in', 'to', 'for', 'with', 'on', 'by', 'a', 'an'}).generate(title_text)
plt.figure(figsize=(10, 6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud of Paper Titles')
plt.savefig('title_wordcloud.png')
plt.close()

# Visualization 4: Bar chart of paper counts by source
source_counts = df_cleaned['source_x'].value_counts().head(5)
plt.figure(figsize=(10, 6))
source_counts.plot(kind='bar', color='#2ca02c')
plt.title('Paper Counts by Source')
plt.xlabel('Source')
plt.ylabel('Number of Papers')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('source_counts.png')
plt.close()

print("\nVisualizations saved as PNG files")