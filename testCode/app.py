from flask import Flask, jsonify
from src.calculator import Calculator

app = Flask(__name__)
calc = Calculator()

@app.route("/")
def home():
    return jsonify({"message": "Welcome to Calculator API"})

@app.route("/add/<int:a>/<int:b>")
def add(a, b):
    return jsonify({"result": calc.add(a, b)})

@app.route("/subtract/<int:a>/<int:b>")
def subtract(a, b):
    return jsonify({"result": calc.subtract(a, b)})

if __name__ == "__main__":
    app.run(debug=True, port=3000)
