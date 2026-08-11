from flask import Flask, render_template, request
from agent import predict_inventory

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    # Get values from HTML form
    data = {
        "UnitPrice": float(request.form["UnitPrice"]),
        "StockQuantity": float(request.form["StockQuantity"]),
        "StockValue": float(request.form["StockValue"]),
        "ReorderLevel": float(request.form["ReorderLevel"]),
        "ReorderQuantity": float(request.form["ReorderQuantity"]),
        "UnitsSold": float(request.form["UnitsSold"]),
        "SalesValue": float(request.form["SalesValue"]),
        "DeliveryTimeDays": float(request.form["DeliveryTimeDays"])
    }

    # Get prediction from AI/ML agent
    result = predict_inventory(data)

    # Send result to result page
    return render_template(
        "result.html",
        result=result["result"],
        recommendation=result["recommendation"],
        prediction=result["prediction"],
        data=data
    )


if __name__ == "__main__":
    app.run(debug=True)