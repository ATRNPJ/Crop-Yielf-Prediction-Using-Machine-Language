from flask import Flask, render_template, request
import pandas as pd
import pickle
import numpy as np

app = Flask(__name__)

# ==========================
# Load Model
# ==========================

model = pickle.load(open("models/best_model.pkl", "rb"))
label_encoders = pickle.load(open("models/label_encoders.pkl", "rb"))
scaler = pickle.load(open("models/scaler.pkl", "rb"))

# ==========================
# Load Dataset
# (For Dropdown Lists)
# ==========================

df = pd.read_csv("data/processed/cleaned_crop_yield.csv")

countries = sorted(df["Area"].unique())
crops = sorted(df["Item"].unique())


# ==========================
# Home Page
# ==========================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================
# Prediction Page
# ==========================

@app.route("/predict")
def predict():
    return render_template(
        "predict.html",
        countries=countries,
        crops=crops
    )


# ==========================
# About Page
# ==========================

@app.route("/about")
def about():
    return render_template("about.html")


# ==========================
# Prediction
# ==========================

@app.route("/result", methods=["POST"])
def result():

    try:

        area = request.form["country"]
        crop = request.form["crop"]

        year = int(request.form["year"])
        temperature = float(request.form["avg_temp"])
        rainfall = float(request.form["average_rain_fall_mm_per_year"])
        pesticides = float(request.form["pesticides_tonnes"])

        # Encode categorical values
        area = label_encoders["Area"].transform([area])[0]
        crop = label_encoders["Item"].transform([crop])[0]

        input_data = np.array([[

            area,
            crop,
            year,
            rainfall,
            pesticides,
            temperature

        ]])

        # Scale for KNN
        input_scaled = scaler.transform(input_data)

        prediction = model.predict(input_scaled)[0]

        prediction = round(prediction, 2)

        return render_template(
            "result.html",
            prediction=prediction
        )

    except Exception as e:

        return render_template(
            "result.html",
            prediction=f"Error : {e}"
        )


# ==========================
# Run Flask
# ==========================

if __name__ == "__main__":
    app.run(debug=True)