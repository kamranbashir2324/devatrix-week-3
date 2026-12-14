from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/convert")
def convert():
    try:
        celsius = float(request.args.get("celsius"))
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid temperature"}), 400

    fahrenheit = (celsius * 9 / 5) + 32

    return jsonify({
        "celsius": celsius,
        "fahrenheit": fahrenheit
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
