from flask import Flask, render_template, request, jsonify
from WorkoutAgent.crew import run_planner   # we’ll add this function
import json

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("planner.html")

@app.route("/generate", methods=["POST"])
def generate():
    user_input = request.json.get("message")

    response = run_planner(user_input)

    return jsonify({
        "response": response
    })

if __name__ == "__main__":
    app.run(debug=True)
