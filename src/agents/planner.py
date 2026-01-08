from typing import Dict, Any, List
from .base import Agent

class PlannerAgent(Agent):
    def __init__(self):
        super().__init__("Planner")

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a plan based on the user request.
        """
        request = state.get("request")
        print(f"[{self.name}] Creating plan for: {request}")

        # In a real scenario, this would call an LLM to generate a plan.
        # For now, we will create a simple mock plan.

        plan = [
            f"Search for top attractions in {request}",
            f"Search for best food in {request}",
            f"Search for weather in {request} next week"
        ]

        state["plan"] = plan
        state["current_step_index"] = 0
        state["gathered_info"] = []

        return state
