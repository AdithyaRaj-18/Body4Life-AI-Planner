from crewai import Crew
from agent import intake_specialist_agent, workout_planner_agent, diet_planner_agent, reviewer_agent
from task import create_intake_task, create_workout_plan_task, create_diet_plan_task, create_review_task
from profile import update_profile, is_profile_complete, profile_summary
from rag import load_knowledge, retrieve_context
import json

load_knowledge()

def run_planner(user_input):

    intake_task = create_intake_task(user_input)

    intake_crew = Crew(
        agents=[intake_specialist_agent],
        tasks=[intake_task],
        verbose=False
    )

    intake_response = intake_crew.kickoff()

    try:
        data = json.loads(intake_response.raw)
    except:
        return "Please provide valid health details."

    updates = data.get("updates", {})
    follow_up = data.get("follow_up")

    for key, value in updates.items():
        if value is not None:
            update_profile(key, value)

    if follow_up:
        return follow_up

    if not is_profile_complete():
        return "Please provide remaining details."

    context = retrieve_context(profile_summary())

    workout_task = create_workout_plan_task(profile_summary(), context)
    diet_task = create_diet_plan_task(profile_summary(), context)
    review_task = create_review_task()

    planning_crew = Crew(
        agents=[workout_planner_agent, diet_planner_agent, reviewer_agent],
        tasks=[workout_task, diet_task, review_task],
        verbose=False
    )

    response = planning_crew.kickoff()

    return response.raw
