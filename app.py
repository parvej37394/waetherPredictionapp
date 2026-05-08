from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# model load
model = pickle.load(open("weather_model.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None

    if request.method == "POST":

        tmin = float(request.form["tmin"])
        tmax = float(request.form["tmax"])
        prcp = float(request.form["prcp"])

        features = np.array([[tmin, tmax, prcp]])

        pred = model.predict(features)

        prediction = round(pred[0], 2)

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)