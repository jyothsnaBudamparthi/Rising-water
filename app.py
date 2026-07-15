from flask import Flask, render_template, request
import pandas as pd
from joblib import load

# -----------------------------
# Flask App Initialization
# -----------------------------

app = Flask(__name__)

# -----------------------------
# Load Model & Scaler
# -----------------------------

model = load("floods.save")
scaler = load("transform.save")

# -----------------------------
# Home Page
# -----------------------------

@app.route("/")
def home():
    return render_template("home.html")

# -----------------------------
# About Page
# -----------------------------

@app.route("/about")
def about():
    return render_template("about.html")

# -----------------------------
# Contact Page
# -----------------------------

@app.route("/contact")
def contact():
    return render_template("contact.html")

# -----------------------------
# Prediction Page
# -----------------------------

@app.route("/predict", methods=["GET"])
def predict():
    return render_template("predict.html")
# -----------------------------
# Predict Flood
# -----------------------------

@app.route("/prediction", methods=["POST"])
def prediction():

    try:

        temperature = float(request.form["temp"])
        humidity = float(request.form["humidity"])
        cloud = float(request.form["cloud"])
        annual = float(request.form["annual"])
        janfeb = float(request.form["janfeb"])
        marmay = float(request.form["marmay"])
        junsep = float(request.form["junsep"])
        octdec = float(request.form["octdec"])
        avgjune = float(request.form["avgjune"])
        subdivision = float(request.form["sub"])

        data = pd.DataFrame([[

            temperature,
            humidity,
            cloud,
            annual,
            janfeb,
            marmay,
            junsep,
            octdec,
            avgjune,
            subdivision

        ]],

        columns=[
    "Temp",
    "Humidity",
    "Cloud Cover",
    "ANNUAL",
    "Jan-Feb",
    "Mar-May",
    "Jun-Sep",
    "Oct-Dec",
    "avgjune",
    "sub"

        ])

        scaled_data = scaler.transform(data)

        prediction = model.predict(scaled_data)

        if prediction[0] == 1:

            return render_template("chance.html")

        else:

            return render_template("no_chance.html")

    except Exception as e:

        return f"Error : {e}"

# -----------------------------
# Run Application
# -----------------------------

if __name__ == "__main__":
    app.run(debug=True)