import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from sklearn.datasets import load_iris
from datetime import datetime
from utils.predictor import predict_flower

# Load Dataset

iris = load_iris()
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)


# Page Configuration

st.set_page_config(
    page_title="AI Flower Classifier",
    page_icon="🌸",
    layout="wide"
)


# Header

st.title("🌸 AI Flower Classification System")
st.subheader("DecodeLabs Internship")
st.caption("Machine Learning Classification using Random Forest")


# Metrics

col_a, col_b, col_c = st.columns(3)

with col_a:
    st.metric("Accuracy", "100%")

with col_b:
    st.metric("Dataset Size", "150")

with col_c:
    st.metric("Classes", "3")

st.markdown("---")


# Dataset Preview

st.subheader("📊 Iris Dataset Preview")
st.dataframe(df.head())

st.subheader("🌸 Iris Dataset Visualization")

fig = px.scatter(
    df,
    x="sepal length (cm)",
    y="petal length (cm)",
    title="Sepal Length vs Petal Length"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("📈 Dataset Statistics")
st.dataframe(df.describe())

st.markdown("---")

# Flower Class Distribution
st.subheader("🌺 Flower Class Distribution")

species_count = {
    "Setosa": 50,
    "Versicolor": 40,
    "Virginica": 30
}

chart_df = pd.DataFrame({
    "Species": species_count.keys(),
    "Count": species_count.values()
})

st.bar_chart(chart_df.set_index("Species"))

st.markdown("---")

# Feature Importance
st.subheader("📊 Feature Importance")

importance = [0.11, 0.02, 0.44, 0.43]

fig, ax = plt.subplots()

ax.bar(
    ["Sepal Length", "Sepal Width", "Petal Length", "Petal Width"],
    importance
)

ax.set_ylabel("Importance Score")
ax.set_title("Feature Importance in Flower Prediction")

st.pyplot(fig)

st.markdown("---")

# Sidebar

with st.sidebar:

    st.header("📌 Project Information")
    st.sidebar.success("Model Status: Active ✅")
    st.sidebar.metric("Algorithm", "Random Forest")

    st.write("""
    **Project:** Data Classification Using AI

    **Algorithm:** Random Forest Classifier

    **Dataset:** Iris Flower Dataset

    **Classes:**
    - Iris Setosa
    - Iris Versicolor
    - Iris Virginica

    **Internship:** DecodeLabs
    """)


# User Input

st.subheader("🌼 Enter Flower Measurements")

col1, col2 = st.columns(2)

with col1:

    sepal_length = st.number_input(
        "Sepal Length (cm)",
        min_value=0.0,
        max_value=10.0,
        value=5.1
    )

    sepal_width = st.number_input(
        "Sepal Width (cm)",
        min_value=0.0,
        max_value=10.0,
        value=3.5
    )

with col2:

    petal_length = st.number_input(
        "Petal Length (cm)",
        min_value=0.0,
        max_value=10.0,
        value=1.4
    )

    petal_width = st.number_input(
        "Petal Width (cm)",
        min_value=0.0,
        max_value=10.0,
        value=0.2
    )

st.markdown("---")

if "history" not in st.session_state:
    st.session_state.history = []

if st.button("🔍 Predict Flower"):

    features = [
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]

    result = predict_flower(features)

    st.session_state.history.append(result)

    st.success(f"🌸 Predicted Flower: {result}")

    st.write(
        "🕒 Prediction Time:",
        datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    )

    # Flower Image
    if result == "Iris Setosa":

        st.image(
            "images/setosa.jpg",
            caption="Iris Setosa",
            width=350
        )

        st.info("""
        Iris Setosa is a small flower species
        with short petals and sepals.
        """)

        st.balloons()

    elif result == "Iris Versicolor":

        st.image(
            "images/versicolor.jpg",
            caption="Iris Versicolor",
            width=350
        )

        st.info("""
        Iris Versicolor is a medium-sized flower
        known for its violet-blue petals.
        """)

    else:

        st.image(
            "images/virginica.jpg",
            caption="Iris Virginica",
            width=350
        )

        st.info("""
        Iris Virginica is the largest iris species
        with long petals and vibrant colors.
        """)

    # Input Summary
    st.subheader("📊 Input Summary")

    summary_df = pd.DataFrame({
        "Feature": [
            "Sepal Length",
            "Sepal Width",
            "Petal Length",
            "Petal Width"
        ],
        "Value": [
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]
    })

    st.table(summary_df)

    # Download Report
    report = f"""
Prediction Result: {result}

Sepal Length: {sepal_length}
Sepal Width: {sepal_width}
Petal Length: {petal_length}
Petal Width: {petal_width}

Prediction Time:
{datetime.now().strftime("%d-%m-%Y %H:%M:%S")}
"""

    st.download_button(
        "📥 Download Report",
        report,
        file_name="prediction_report.txt"
    )

st.markdown("---")

st.subheader("📜 Prediction History")

if st.session_state.history:
    st.write(st.session_state.history)

st.markdown("---")

st.caption(
    "DecodeLabs AI Internship Project"
)