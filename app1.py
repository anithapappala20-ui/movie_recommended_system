import streamlit as st
import pickle
import pandas as pd
import requests

# ------------------------------
# 1. Function to fetch movie poster using TMDB API
# ------------------------------
def fetch_poster(movie_id):
    # Return a placeholder image for all movies
    return "https://via.placeholder.com/500x750?text=No+Poster"
# ------------------------------
# 2. Recommendation function
# ------------------------------
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = similarity[index]
    movie_list = sorted(
        list(enumerate(distances)), reverse=True, key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movie_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))
    return recommended_movies, recommended_posters

# ------------------------------
# 3. Load Data
# ------------------------------
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# ------------------------------
# 4. Streamlit App UI
# ------------------------------
st.set_page_config(page_title="🎬 Movie Recommender", layout="wide")
st.title("🎥 Movie Recommendation System")
st.markdown("Get similar movie suggestions based on the TMDB dataset")

selected_movie_name = st.selectbox(
    "Select a movie:",
    movies['title'].values
)

if st.button('Show Recommendations'):
    with st.spinner("Fetching recommendations..."):
        names, posters = recommend(selected_movie_name)

    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            st.image(posters[i], use_container_width=True)
            st.caption(names[i])