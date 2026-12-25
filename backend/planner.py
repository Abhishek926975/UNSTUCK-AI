
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from sarvamai import SarvamAI

# ---------------------------------
# 1. Configuration
# ---------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

api_key = os.getenv("SARVAM_API_KEY")

if not api_key:
    raise ValueError("SARVAM_API_KEY not found in .env")

client = SarvamAI(api_subscription_key=api_key.strip())


# ---------------------------------
# 2. Response Validation
# ---------------------------------

def validate_plan(plan: dict) -> dict:

    if not isinstance(plan, dict):
        raise ValueError("Plan must be a JSON object")

    if not isinstance(plan.get("goal"), str) or not plan["goal"].strip():
        raise ValueError("Plan is missing a valid goal")

    tasks = plan.get("tasks")

    if not isinstance(tasks, list) or not 3 <= len(tasks) <= 7:
        raise ValueError("Plan must contain between 3 and 7 tasks")

    for index, task in enumerate(tasks, start=1):

        if not isinstance(task, dict):
            raise ValueError(f"Task {index} must be an object")

        required = [
            "id",
            "title",
            "description",
            "estimated_minutes",
            "priority",
            "first_action"
        ]

        for field in required:
            if field not in task:
                raise ValueError(f"Task {index} is missing: {field}")

        if not isinstance(task["title"], str) or not task["title"].strip():
            raise ValueError(f"Task {index} has an invalid title")

        if not isinstance(task["description"], str):
            raise ValueError(f"Task {index} has an invalid description")

        if not isinstance(task["first_action"], str) or not task["first_action"].strip():
            raise ValueError(f"Task {index} has an invalid first action")

        if type(task["estimated_minutes"]) is not int or task["estimated_minutes"] <= 0:
            raise ValueError(f"Task {index} has an invalid time estimate")

        if task["priority"] not in ["high", "medium", "low"]:
            raise ValueError(f"Task {index} has an invalid priority")

    return plan


# ---------------------------------
# 3. AI Planner
# ---------------------------------

def create_plan(goal: str) -> dict:

    if not goal or not goal.strip():
        raise ValueError("Please provide a goal")

    print("\nUNSTUCK AI is creating your plan...")

    response = client.chat.completions_v2(
        model="sarvam-105b",
        messages=[
            {
                "role": "system",
                "content": """
You are UNSTUCK AI, an intelligent productivity planner.

Convert the user's goal into a realistic execution plan.

Return ONLY valid JSON. No Markdown or code fences.

Use this structure:

{
    "goal": "string",
    "tasks": [
        {
            "id": 1,
            "title": "string",
            "description": "string",
            "estimated_minutes": 30,
            "priority": "high",
            "first_action": "string"
        }
    ]
}

Rules:
- Generate 3 to 7 meaningful tasks.
- Priority must be high, medium, or low.
- Each task must have a specific first action.
- Keep time estimates realistic.
- Avoid vague tasks.
"""
            },
            {
                "role": "user",
                "content": goal.strip()
            }
        ],
        max_tokens=1500,
        reasoning_effort="none"
    )

    # ---------------------------------
    # 4. Extract Model Response
    # ---------------------------------

    if not response.choices:
        raise ValueError("Sarvam returned no response choices")

    choice = response.choices[0]
    content = choice.message.content

    if not content or not content.strip():
        raise ValueError(
            f"Sarvam returned empty content. Finish reason: {choice.finish_reason}"
        )

    # Remove accidental Markdown fences
    content = content.strip()

    if content.startswith("```"):
        content = content.split("\n", 1)[1]
        content = content.rsplit("```", 1)[0].strip()

    # ---------------------------------
    # 5. Parse and Validate JSON
    # ---------------------------------

    try:
        plan = json.loads(content)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Sarvam returned invalid JSON: {error}"
        ) from error

    return validate_plan(plan)


# ---------------------------------
# 6. Run Planner
# ---------------------------------

if __name__ == "__main__":

    user_goal = input(
        "\nWhat do you want to accomplish?\n> "
    ).strip()

    try:
        plan = create_plan(user_goal)

        print("\n========== UNSTUCK AI PLAN ==========")
        print(json.dumps(plan, indent=4, ensure_ascii=False))

        total_minutes = sum(
            task["estimated_minutes"] for task in plan["tasks"]
        )

        print("\n========== PLAN SUMMARY ==========")
        print("Total tasks:", len(plan["tasks"]))
        print("Estimated total time:", total_minutes, "minutes")
        print("First action:", plan["tasks"][0]["first_action"])

        print("\nPlanner completed successfully!")

    except Exception as error:
        print("\nPlanner Error:", error)
