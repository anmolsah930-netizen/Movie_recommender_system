import streamlit as st
import pickle
import pandas as pd
import requests
Api_key = '2cbc41bdd811ce589edc07cac4ce98b8'
similarity = pickle.load(open('similarity.pkl', 'rb'))
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={Api_key}"
    data = requests.get(url).json()
    poster_path = data["poster_path"]
    return "https://image.tmdb.org/t/p/w500" + poster_path
def recommend(movie):
    movie_index = movies[movies['title']==movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)),  key = lambda x:x[1] , reverse = True)

    recommended_movie = []
    recommended_posters = []
    for i in movies_list[1:6]:
        # movie_id = i[0]
        #fetch poster from API
        movies_id = movies.iloc[i[0]].movie_id
        recommended_movie.append(movies.iloc[i[0]]['title'])
        recommended_posters.append(fetch_poster(movies_id))
    return recommended_movie , recommended_posters
movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
st.title('Movie Recommender System')

Selected_movie = st.selectbox('Select Movie Recommendation System',movies['title'].values)

if st.button('Recommend'):
    recommended_movies , recommended_posters = recommend(Selected_movie)
    # st.write('Recommending Movie Recommendation')
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
     st.image(recommended_posters[0])
     st.text(recommended_movies[0])

    with col2:
     st.image(recommended_posters[1])
     st.text(recommended_movies[1])

    with col3:
     st.image(recommended_posters[2])
     st.text(recommended_movies[2])

    with col4:
     st.image(recommended_posters[3])
     st.text(recommended_movies[3])

    with col5:
     st.image(recommended_posters[4])
     st.text(recommended_movies[4])