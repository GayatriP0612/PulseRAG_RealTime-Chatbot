import json
from app.gemini_client import GeminiClient
from app.models.pydantic_models import Plan

PLANNER_PROMPT = """
You are a safe planning agent.
Return ONLY a JSON object with a plan.
Do not reveal reasoning or chain-of-thought.
Use available tools: retrieve, summarize, fetch_latest, run_dag.
Choose minimal actions required.

Output format:
{
  "plan": [
    {"action": "retrieve", "params": {"top_k": 8}},
    {"action": "summarize", "params": {"length": "short"}}
  ],
  "reasoning": "1–2 sentence justification"
}
"""

class PlannerAgent:
    def __init__(self, gemini_client: GeminiClient):
        self.gemini_client = gemini_client

    def plan(self, query: str) -> Plan:
        prompt = f"{PLANNER_PROMPT}\n\nUser Query: {query}"
        response_text = self.gemini_client.generate_content(prompt)
        
        # Clean up response if it contains markdown code blocks
        cleaned_response = response_text.replace("```json", "").replace("```", "").strip()
        
        try:
            plan_dict = json.loads(cleaned_response)
            return Plan(**plan_dict)
        except json.JSONDecodeError:
            # Fallback plan if JSON fails
            return Plan(
                plan=[{"action": "retrieve", "params": {"top_k": 5}}],
                reasoning="Failed to parse plan, defaulting to retrieval."
            )
