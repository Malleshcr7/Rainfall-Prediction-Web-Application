import os
import requests
from typing import Dict, Any
from .base import Agent

class SearcherAgent(Agent):
    def __init__(self):
        super().__init__("Searcher")
        self.api_key = os.getenv("GOOGLE_API_KEY")
        self.cx = os.getenv("GOOGLE_CX")

    def process(self, state: Dict[str, Any]) -> Dict[str, Any]:
        plan = state.get("plan", [])
        index = state.get("current_step_index", 0)

        if index >= len(plan):
            print(f"[{self.name}] No more steps to execute.")
            return state

        current_task = plan[index]
        print(f"[{self.name}] Searching for: {current_task}")

        # If we have API keys, perform a real search
        if self.api_key and self.cx:
            try:
                results = self._google_search(current_task)
                state["gathered_info"].append({
                    "task": current_task,
                    "results": results
                })
            except Exception as e:
                print(f"[{self.name}] Search failed: {e}")
                state["gathered_info"].append({
                    "task": current_task,
                    "error": str(e)
                })
        else:
            # Mock results if no API key
            print(f"[{self.name}] No API key found. returning mock results.")
            state["gathered_info"].append({
                "task": current_task,
                "results": [f"Mock result for {current_task} 1", f"Mock result for {current_task} 2"]
            })

        return state

    def _google_search(self, query):
        url = "https://www.googleapis.com/customsearch/v1"
        params = {
            "key": self.api_key,
            "cx": self.cx,
            "q": query,
            "num": 3 # Limit to 3 results
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()

        results = []
        if "items" in data:
            for item in data["items"]:
                results.append(f"{item['title']}: {item['snippet']}")
        return results
