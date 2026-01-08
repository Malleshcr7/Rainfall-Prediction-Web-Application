from typing import Dict, Any
from .base import Agent

class EvaluatorAgent(Agent):
    def __init__(self):
        super().__init__("Evaluator")

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        print(f"[{self.name}] Evaluating progress...")

        # Simple evaluation logic: just check if we have results for the current step
        # In a real system, an LLM would evaluate the quality of the results.

        gathered_info = state.get("gathered_info", [])
        if not gathered_info:
             print(f"[{self.name}] No info gathered yet.")
             return state

        latest_info = gathered_info[-1]

        # Logic to decide if we need to replan
        # For this demo, we assume success if we got results (mock or real)
        if "error" in latest_info:
             print(f"[{self.name}] Step failed with error.")
             # Could trigger replan logic here
        else:
             print(f"[{self.name}] Step looks good.")
             state["current_step_index"] += 1

        # Check if plan is complete
        plan = state.get("plan", [])
        index = state.get("current_step_index", 0)

        if index >= len(plan):
            state["status"] = "complete"
        else:
            state["status"] = "in_progress"

        return state
