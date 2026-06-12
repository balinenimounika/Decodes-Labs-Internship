import joblib

model = joblib.load("model.pkl")

flower_names = [
    "Iris Setosa",
    "Iris Versicolor",
    "Iris Virginica"
]

def predict_flower(features):

    prediction = model.predict([features])[0]
    return flower_names[prediction]