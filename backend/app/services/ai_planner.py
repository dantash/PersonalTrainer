import json
from datetime import date, timedelta

from openai import OpenAI

from app.core.config import settings


def _fallback_plan(profile: dict, plan: dict) -> list[dict]:
    start = date.today()
    training_days = [day.strip().lower()[:3] for day in profile.get("training_days", [])]
    if not training_days:
        training_days = ["mon", "wed", "fri"]

    items: list[dict] = []
    for day_idx in range(plan["weeks"] * 7):
        current = start + timedelta(days=day_idx)
        if current.strftime("%a").lower()[:3] in training_days:
            items.append(
                {
                    "date": current.isoformat(),
                    "title": f"{plan['modality'].title()} Session",
                    "details": "Base training session with warm-up, main set, cool-down.",
                    "planned_distance_km": max(2.0, float(plan["performance_distance_km"]) * 0.25),
                }
            )
    return items


def generate_plan(profile: dict, plan: dict) -> list[dict]:
    if not settings.openai_api_key:
        return _fallback_plan(profile, plan)

    prompt = (
        "Create a JSON array training plan. "
        f"Modality={plan['modality']}, weeks={plan['weeks']}, include_current_workouts={plan['include_current_workouts']}. "
        f"Best recent performance={plan['best_recent_performance']} at {plan['performance_distance_km']}km. "
        f"Athlete profile age={profile.get('age')}, height_cm={profile.get('height_cm')}, weight_kg={profile.get('weight_kg')}, "
        f"training_days={profile.get('training_days')}, long_training_days={profile.get('long_training_days')}, "
        f"latest_race_modality={profile.get('latest_race_modality')}, latest_race_performance={profile.get('latest_race_performance')}. "
        "Return ONLY JSON array with items: date(YYYY-MM-DD), title, details, planned_distance_km."
    )

    client = OpenAI(api_key=settings.openai_api_key)
    resp = client.responses.create(model="gpt-5-mini", input=prompt)
    return json.loads(resp.output_text)