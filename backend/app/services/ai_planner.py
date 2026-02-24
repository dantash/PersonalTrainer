from typing import List, Dict
import openai

class AIPlanner:
    def __init__(self, api_key: str):
        openai.api_key = api_key

    def generate_workout_plan(self, user_data: Dict, goals: List[str]) -> Dict:
        prompt = self._create_prompt(user_data, goals)
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return self._parse_response(response)

    def _create_prompt(self, user_data: Dict, goals: List[str]) -> str:
        prompt = f"Create a personalized workout plan for a user with the following data:\n"
        prompt += f"Height: {user_data.get('height')} cm\n"
        prompt += f"Weight: {user_data.get('weight')} kg\n"
        prompt += f"Age: {user_data.get('age')} years\n"
        prompt += f"Training Preferences: {', '.join(user_data.get('preferences', []))}\n"
        prompt += f"Goals: {', '.join(goals)}\n"
        prompt += "The plan should include exercises, sets, reps, and duration."
        return prompt

    def _parse_response(self, response) -> Dict:
        workout_plan = response['choices'][0]['message']['content']
        return {"workout_plan": workout_plan}