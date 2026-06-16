# 🎬 AI Movie Recommendation System

An AI-powered Movie Recommendation System built using **Python, Streamlit, Scikit-Learn, and Plotly**. This application recommends movies based on user-selected genres using **TF-IDF Vectorization** and **Cosine Similarity**, providing personalized movie suggestions through a clean and interactive web interface.

---

## 🚀 Features

✅ AI-Based Movie Recommendations

✅ Genre Selection using Multi-Select

✅ Content-Based Filtering

✅ TF-IDF Vectorization

✅ Cosine Similarity Matching

✅ Rating Filter

✅ Release Year Filter

✅ Adjustable Recommendation Count

✅ Search History Tracking

✅ Interactive Recommendation Score Visualization

✅ Genre Distribution Analytics

✅ Professional Streamlit Dashboard

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-Learn
- Plotly
- TF-IDF Vectorization
- Cosine Similarity

---

## 📂 Project Structure

```text
Task3_AI_Recommendation_System/
│
├── app.py
├── movies.csv
├── requirements.txt
└── README.md
```

---

## 📊 Dataset

The dataset contains:

| Column | Description |
|----------|------------|
| Movie | Movie Name |
| Genre | Movie Genres |
| Rating | IMDb Rating |
| Year | Release Year |

Example:

```csv
Movie,Genre,Rating,Year
Inception,Action Sci-Fi Thriller,8.8,2010
Interstellar,Sci-Fi Adventure Drama,8.7,2014
Titanic,Romance Drama,7.9,1997
```

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/balinenimounika/Decodes-Labs-Internship.git
```

### 2️⃣ Navigate to Project Folder

```bash
cd Decodes-Labs-Internship/Task3_AI_Recommendation_System
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install streamlit pandas scikit-learn plotly
```



## ▶️ Run Application


streamlit run app.py


The application will open automatically in your browser.



## 🤖 How It Works

### Step 1
User selects favorite genres.

### Step 2
Genres are converted into numerical vectors using TF-IDF.

### Step 3
Cosine Similarity calculates similarity between user preferences and movie genres.

### Step 4
Movies are ranked based on similarity scores.

### Step 5
Top recommendations are displayed with:

- Movie Name
- Rating
- Release Year
- Match Percentage
- Recommendation Explanation



## 📈 Visualizations

### 🎯 Recommendation Score Chart
Displays similarity scores of recommended movies.

### 🎭 Genre Distribution Chart
Shows genre frequency distribution across the dataset.



## 📸 Application Preview

Features include:

- Interactive Dashboard
- Search History
- Sidebar Filters
- Recommendation Analytics
- AI-Powered Suggestions



## 💡 Future Enhancements

- Movie Poster Integration
- OMDb API Integration
- User Authentication
- Hybrid Recommendation System
- Favorite Movies Watchlist
- Advanced Analytics Dashboard



## 🎓 Internship Project

Developed as part of the **DecodeLabs AI Internship Program**.


## ⭐ If you like this project

Give it a Star ⭐ on GitHub and share your feedback!