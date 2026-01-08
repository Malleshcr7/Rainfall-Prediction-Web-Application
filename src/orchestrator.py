from typing import Dict, Any
from dotenv import load_dotenv

from agents.planner import PlannerAgent
from agents.searcher import SearcherAgent
from agents.evaluator import EvaluatorAgent
from agents.reporter import ReporterAgent

# Load env variables
load_dotenv()

class Orchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.searcher = SearcherAgent()
        self.evaluator = EvaluatorAgent()
        self.reporter = ReporterAgent()

    def run(self, user_request: str):
        state = {
            "request": user_request,
            "status": "starting"
        }

        # 1. Plan
        state = self.planner.process(state)

        # Loop: Execute -> Search -> Replan (Evaluator check) -> Evaluate
        max_steps = 10
        steps = 0

        while state["status"] != "complete" and steps < max_steps:
            # 2. Search / Execute
            state = self.searcher.process(state)

            # 3. Evaluate (which also updates the step index, acting as "Replan" decision maker)
            state = self.evaluator.process(state)

            steps += 1

        # 4. Report
        state = self.reporter.process(state)

        return state["final_report"]

if __name__ == "__main__":
    # Simple test
    orchestrator = Orchestrator()
    result = orchestrator.run("Trip to Paris")
    print(result)
