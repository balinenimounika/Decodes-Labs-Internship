# 🌸 AI Flower Classification System

## 📌 Overview

The AI Flower Classification System is a Machine Learning web application developed as part of the **DecodeLabs AI Internship**. The application predicts the species of an Iris flower based on user-provided measurements using a **Random Forest Classifier** trained on the famous Iris Dataset.

The project demonstrates data classification, machine learning model training, data visualization, and interactive web application development using Streamlit.

---

## 🚀 Features

- 🌸 Predicts Iris Flower Species
- 📊 Dataset Preview
- 📈 Dataset Statistics
- 🌺 Flower Class Distribution Chart
- 📉 Feature Importance Visualization
- 📌 Interactive Data Visualization using Plotly
- 🖼️ Flower Image Display
- ⏰ Prediction Timestamp
- 📋 Input Summary Table
- 📥 Download Prediction Report
- 📜 Prediction History
- 🎨 User-Friendly Streamlit Interface

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Scikit-Learn
- Pandas
- Matplotlib
- Plotly
- Joblib

---

## 📂 Project Structure

```text
Task2_Iris_Flower/
│
├── app.py
├── train_model.py
├── model.pkl
├── requirements.txt
├── README.md
│
├── utils/
│   └── predictor.py
│
├── images/
│   ├── setosa.jpg
│   ├── versicolor.jpg
│   └── virginica.jpg
│
└── screenshots/
```

## 📊 Dataset Information

The project uses the Iris Dataset, which contains:

- 150 flower samples
- 3 flower species:
  - Iris Setosa
  - Iris Versicolor
  - Iris Virginica

### Features Used

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

---

## 🤖 Machine Learning Model

### Algorithm Used

**Random Forest Classifier**

The model is trained using Scikit-Learn and saved using Joblib for future predictions.

### Model Performance

- Accuracy: **100%**
- Dataset Size: **150 Records**
- Number of Classes: **3**

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/balinenimounika/Decodes-Labs-Internship.git
```

### Navigate to Project Directory

```bash
cd Task2_Iris_Flower
```

### Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## ▶️ Train the Model

```bash
python train_model.py
```

### Output

```text
Accuracy: 100.00%
Model Saved Successfully
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

OR

```bash
py -m streamlit run app.py
```

---

## 📸 Application Modules

### Home Dashboard

- Dataset Preview
- Dataset Statistics
- Class Distribution Chart
- Feature Importance Chart
- Interactive Visualizations

### Prediction Module

- User Input Fields
- Flower Species Prediction
- Flower Image Display
- Prediction Time
- Input Summary

### Additional Features

- Download Prediction Report
- Prediction History
- Sidebar Project Information

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Machine Learning Classification
- Random Forest Algorithm
- Data Analysis and Visualization
- Streamlit Web Development
- Model Deployment Concepts
- Working with Real-world Datasets

---


## 🏆 Internship

This project was successfully developed and completed as part of the **DecodeLabs AI Internship Program**.

### Thank You for Visiting!

If you found this project helpful, consider giving it a ⭐ Star on GitHub.
