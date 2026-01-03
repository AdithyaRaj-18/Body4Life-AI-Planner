from crewai import Task
from agent import intake_specialist_agent, workout_planner_agent, diet_planner_agent, reviewer_agent

def create_intake_task(user_input):
    return Task(
        description=(
            f"User says: {user_input}. "
            "Extract ONLY health data explicitly mentioned. "
            "DO NOT guess, infer, or ask questions. "
            "Return strictly valid JSON. "
            "Use null for missing values. "
            "Schema: { "
            "\"updates\": { "
            "\"age\": number|null, "
            "\"height\": number|null, "
            "\"weight\": number|null, "
            "\"medical_conditions\": string|null, "
            "\"medications\": string|null, "
            "\"goal\": string|null "
            "} }"
        ),
        expected_output="Strict JSON only.",
        agent=intake_specialist_agent
    )

def create_workout_plan_task(profile, context):
    return Task(
        description=f"User Profile:\n{profile}\nContext:\n{context}\nCreate a workout plan.",
        expected_output="Detailed workout plan.",
        agent=workout_planner_agent
    )

def create_diet_plan_task(profile, context):
    return Task(
        description=f"User Profile:\n{profile}\nContext:\n{context}\nCreate a diet plan.",
        expected_output="Detailed diet plan.",
        agent=diet_planner_agent
    )

def create_review_task():
    return Task(
        description="Review and refine the workout and diet plans.",
        expected_output="Final refined plan.",
        agent=reviewer_agent
    )
