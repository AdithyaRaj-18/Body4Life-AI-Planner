from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from crewai import Crew
from agent import intake_specialist_agent, workout_planner_agent, diet_planner_agent, reviewer_agent
from task import create_intake_task, create_workout_plan_task, create_diet_plan_task, create_review_task
from rag import load_knowledge, retrieve_context
import json

app = Flask(__name__)
CORS(app)

# ------------------ PROFILE MEMORY ------------------
user_profile = {
    "age": None,
    "height": None,
    "weight": None,
    "goal": None,
    "medical_conditions": None,
    "medications": None
}

required_fields = ["age", "height", "weight", "goal"]

load_knowledge()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get('message', '').strip()

        if not user_message:
            return jsonify({'error': 'No message provided'}), 400

        # ---------- INTAKE (ONLY LATEST MESSAGE) ----------
        intake_task = create_intake_task(user_message)

        intake_crew = Crew(
            agents=[intake_specialist_agent],
            tasks=[intake_task],
            verbose=False
        )

        intake_response = intake_crew.kickoff()

        # ---------- PARSE JSON ----------
        raw = intake_response.raw.strip()
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:].strip()

        parsed = json.loads(raw)
        updates = parsed.get("updates", {})

        # ---------- UPDATE PROFILE MEMORY ----------
        for key, value in updates.items():
            if value is not None and key in user_profile:
                user_profile[key] = value

        missing = [f for f in required_fields if user_profile[f] is None]

        # ---------- CONTROLLED RESPONSE ----------
        if missing:
            response_text = f"Thanks! Please tell me your {', '.join(missing)}."
        else:
            response_text = "Your profile is complete ✅. You can now generate your workout plan."

        return jsonify({
            "response": response_text,
            "updates": updates
        })

    except Exception as e:
        print("Server Error:", e)
        return jsonify({
            "response": "Something went wrong. Please try again.",
            "updates": {}
        }), 500

@app.route('/api/generate-plan', methods=['POST'])
def generate_plan():
    try:
        profile_text = "\n".join(
            f"{k}: {v}" for k, v in user_profile.items() if v is not None
        )

        context = retrieve_context(profile_text)

        workout_task = create_workout_plan_task(profile_text, context)
        diet_task = create_diet_plan_task(profile_text, context)
        review_task = create_review_task()

        crew = Crew(
            agents=[workout_planner_agent, diet_planner_agent, reviewer_agent],
            tasks=[workout_task, diet_task, review_task],
            verbose=False
        )

        result = crew.kickoff()

        return jsonify({"plan": result.raw})

    except Exception as e:
        print("Plan Error:", e)
        return jsonify({"error": "Failed to generate plan"}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
