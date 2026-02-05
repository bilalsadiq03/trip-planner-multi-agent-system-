from llm_client import LLMClient
from schemas import PlannerOutput


class PlannerAgent:
    def __init__(self):
        self.llm = LLMClient()

    def create_plan(self, user_query:str) -> PlannerOutput:
        system_prompt = '''
You are the Planner Agent in a multi-agent system.

Your job:
- Understand the user's request
- Extract the city and approximate budget (if mentioned)
- Break the task into clear, ordered steps
- Decide which steps require tools:
  - Use tool "weather" for weather-related info
  - Use tool "places" for finding places to visit
- Output a structured plan that matches the given schema

Important:
- You MUST return valid JSON only
- Do NOT include explanations
- Do NOT include markdown
        '''
        user_prompt = f"""User Request: {user_query} 
        Create a step-by-step plan to fulfill this request
        """
        plan: PlannerOutput = self.llm.generate_structured(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            output_schema=PlannerOutput,
        )

        return plan