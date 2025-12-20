from flask import Flask, render_template, request, jsonify
from predict_pipeline import predict_price

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.form
        result = predict_price(
            present_price=data.get("present_price"),
            kms_driven=data.get("kms_driven"),
            owner=data.get("owner"),
            age=data.get("age"),
            fuel_type=data.get("fuel_type"),
            seller_type=data.get("seller_type"),
            transmission=data.get("transmission")
        )

        if isinstance(result, dict):
            price = result["price"]
            if result.get("used_fallback"):
                return jsonify({
                    "success": True,
                    "price": price,
                    "formatted_price": f"₹ {price:.2f} Lakhs",
                    "fallback": True,
                    "message": "Using approximate estimate due to model limitations."
                })
            else:
                return jsonify({
                    "success": True,
                    "price": price,
                    "formatted_price": f"₹ {price:.2f} Lakhs"
                })
        else:
            return jsonify({
                "success": True,
                "price": result,
                "formatted_price": f"₹ {float(result):.2f} Lakhs"
            })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


if __name__ == "__main__":
    app.run(debug=True)
