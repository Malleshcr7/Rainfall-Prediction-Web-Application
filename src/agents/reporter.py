from typing import Dict, Any
from .base import Agent

class ReporterAgent(Agent):
    def __init__(self):
        super().__init__("Reporter")

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        print(f"[{self.name}] Generating final report...")

        request = state.get("request")
        gathered_info = state.get("gathered_info", [])

        report = f"Travel Plan for: {request}\n"
        report += "=" * 30 + "\n\n"

        for info in gathered_info:
            task = info.get("task")
            results = info.get("results", [])
            error = info.get("error")

            report += f"### {task}\n"
            if error:
                report += f"Error: {error}\n"
            else:
                for idx, res in enumerate(results, 1):
                    report += f"{idx}. {res}\n"
            report += "\n"

        state["final_report"] = report
        return state
