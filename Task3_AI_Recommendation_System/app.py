import pandas as pd
import streamlit as st
import plotly.express as px
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

#  PAGE CONFIG 
st.set_page_config(
    page_title="AI Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

#  HEADER 
st.title("🎬 AI Movie Recommendation System")

st.markdown("""
### 🤖 AI-Powered Recommendation Engine

Discover movies using Machine Learning

**Technologies Used**
- TF-IDF Vectorization
- Cosine Similarity
- Content-Based Filtering
- Interactive Dashboard
""")

st.write(
    "Get movie recommendations based on your favorite genres using AI similarity matching."
)

# LOAD DATA 
try:
    movies = pd.read_csv("movies.csv")
except FileNotFoundError:
    st.error("movies.csv file not found!")
    st.stop()

required_columns = ["Movie", "Genre", "Rating", "Year"]

for col in required_columns:
    if col not in movies.columns:
        st.error(f"Missing column: {col}")
        st.stop()

#  SIDEBAR 
st.sidebar.header("⚙️ Filters")

top_n = st.sidebar.slider(
    "Number of Recommendations",
    1,
    10,
    5
)

min_rating = st.sidebar.slider(
    "Minimum Rating",
    1.0,
    10.0,
    7.0
)

min_year = st.sidebar.slider(
    "Minimum Release Year",
    1990,
    2025,
    2000
)

#  FILTER DATA
movies = movies[
    (movies["Rating"] >= min_rating)
    & (movies["Year"] >= min_year)
]

# GENRE LIST 
genres = [
    "Action",
    "Adventure",
    "Sci-Fi",
    "Drama",
    "Romance",
    "Fantasy",
    "Comedy",
    "Crime",
    "Thriller",
    "Biography",
    "History",
    "Mystery",
    "Horror",
    "War"
]

# DASHBOARD METRICS 
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "🎬 Movies Available",
        len(movies)
    )

with col2:
    st.metric(
        "🎭 Genres Available",
        len(genres)
    )

#  SEARCH HISTORY 
if "history" not in st.session_state:
    st.session_state.history = []

# USER INPUT 
selected_genres = st.multiselect(
    "🎭 Select Your Favorite Genres",
    genres,
    default=["Action"]
)

user_input = " ".join(selected_genres)

# TF-IDF 
vectorizer = TfidfVectorizer()
genre_matrix = vectorizer.fit_transform(movies["Genre"])

# BUTTON 
if st.button("🎯 Get Recommendations"):

    if not user_input.strip():
        st.warning("Please select at least one genre.")
    else:

        # Save Search History
        st.session_state.history.append(user_input)

        # Transform User Input
        user_vector = vectorizer.transform([user_input])

        # Similarity
        similarity_scores = cosine_similarity(
            user_vector,
            genre_matrix
        )

        # Add Similarity Column
        movies["Similarity"] = similarity_scores[0]

        # Sort Movies
        recommendations = movies.sort_values(
            by="Similarity",
            ascending=False
        )

        #  RECOMMENDATIONS         
        st.subheader("🎯 Top Recommendations")

        for _, row in recommendations.head(top_n).iterrows():

            st.markdown(f"## 🎬 {row['Movie']}")

            c1, c2, c3 = st.columns(3)

            with c1:
                st.metric(
                    "⭐ Rating",
                    row["Rating"]
                )

            with c2:
                st.metric(
                    "📅 Year",
                    int(row["Year"])
                )

            with c3:
                st.metric(
                    "🎯 Match",
                    f"{row['Similarity']*100:.1f}%"
                )

            st.write(f"🎭 Genre: {row['Genre']}")

            st.progress(float(row["Similarity"]))

            st.info(
                f"Why Recommended? Genres matched with: {row['Genre']}"
            )

            st.divider()

        #  BAR CHART
        chart_data = recommendations.head(top_n)

        fig = px.bar(
            chart_data,
            x="Movie",
            y="Similarity",
            text="Similarity",
            title="🎯 Recommendation Scores"
        )

        fig.update_traces(
            texttemplate="%{y:.2f}",
            textposition="outside"
        )

        fig.update_layout(
            height=500
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # PIE CHART 
        genre_count = {}

        for genre_text in movies["Genre"]:
            for genre in genre_text.split():
                genre_count[genre] = (
                    genre_count.get(genre, 0) + 1
                )

        genre_df = pd.DataFrame(
            genre_count.items(),
            columns=["Genre", "Count"]
        )

        fig2 = px.pie(
            genre_df,
            names="Genre",
            values="Count",
            title="🎭 Genre Distribution in Dataset"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

# SEARCH HISTORY SIDEBAR 
st.sidebar.subheader("🔍 Search History")

for item in st.session_state.history[-5:]:
    st.sidebar.write(item)

#  FOOTER 
st.markdown("---")

st.markdown("""
### 🚀 Project Information

**Technologies Used**
- Python
- Streamlit
- Pandas
- Scikit-Learn
- Plotly
- TF-IDF
- Cosine Similarity
""")