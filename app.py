# Streamlit Movie Recommender App

# 1. Import Required Libraries
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

# 2. Load the CSV file
df = pd.read_csv('tmdb_5000_movies.csv')
df['overview'] = df['overview'].fillna('')  # Fill empty overviews with blank

# 3. Convert overview into TF-IDF vectors
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(df['overview'])

# 4. Calculate similarity between all movies
cosine_sim = linear_kernel(tfidf_matrix, tfidf_matrix)

# 5. Create a lookup table: movie title → index
indices = pd.Series(df.index, index=df['title']).drop_duplicates()

# 6. Function to recommend 5 similar movies
def recommend_movie(title, cosine_sim=cosine_sim):
    if title not in indices:
        return ["Sorry, movie not found. Please select from dropdown."]
    
    idx = indices[title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:6]  # Skip the first one (it's the movie itself)
    movie_indices = [i[0] for i in sim_scores]
    return df['title'].iloc[movie_indices]

# 7. Streamlit UI
st.title('🎬 Movie Recommendation System')
st.write('👋 Hello! Choose a movie and we’ll show you 5 similar movies!')

# Dropdown of all movie titles
movie_list = df['title'].values
selected_movie = st.selectbox("🔽 Select a movie:", movie_list)

# Recommend button
if st.button('🎯 Recommend Similar Movies'):
    st.write("### 📽️ Recommended Movies:")
    recommendations = recommend_movie(selected_movie)
    for i, movie in enumerate(recommendations, 1):
        st.write(f"{i}. {movie}")
