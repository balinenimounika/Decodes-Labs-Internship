import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page Configuration
st.set_page_config(
    page_title="AI Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

# Title
st.title("🎬 AI Movie Recommendation System")
st.write("Get movie recommendations based on your favorite genres using AI similarity matching.")

# Load Dataset
try:
    movies = pd.read_csv("movies.csv")
except FileNotFoundError:
    st.error("movies.csv file not found!")
    st.stop()

# Check Required Columns
required_columns = ["Movie", "Genre", "Rating", "Year"]

for col in required_columns:
    if col not in movies.columns:
        st.error(f"Missing column: {col}")
        st.stop()

# Convert genres into vectors
vectorizer = TfidfVectorizer()
genre_matrix = vectorizer.fit_transform(movies["Genre"])

# User Input
user_input = st.text_input(
    "Enter your favorite genres:",
    placeholder="Example: Action Sci-Fi Drama"
)

# Recommendation Button
if st.button("Get Recommendations"):

    if user_input.strip() == "":
        st.warning("Please enter at least one genre.")
    else:

        # Transform user preference
        user_vector = vectorizer.transform([user_input])

        # Similarity Score
        similarity_scores = cosine_similarity(
            user_vector,
            genre_matrix
        )

        # Add similarity column
        movies["Similarity"] = similarity_scores[0]

        # Sort recommendations
        recommendations = movies.sort_values(
            by="Similarity",
            ascending=False
        )

        st.subheader("🎯 Top 5 Recommendations")

        for _, row in recommendations.head(5).iterrows():

            st.markdown(
                f"""
### 🎬 {row['Movie']}

⭐ **Rating:** {row['Rating']}/10

📅 **Year:** {row['Year']}

🎯 **Match Score:** {row['Similarity'] * 100:.2f}%

---
"""
            )

# Footer
st.markdown("---")
st.caption("Built using Python, Pandas, Scikit-Learn, TF-IDF & Cosine Similarity")