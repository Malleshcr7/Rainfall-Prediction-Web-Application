import sys
import os

# Add src to python path to make imports work easily from root
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from src.orchestrator import Orchestrator

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <request>")
        sys.exit(1)

    request = sys.argv[1]
    orchestrator = Orchestrator()
    print(f"Starting travel planner for: {request}\n")

    report = orchestrator.run(request)

    print("\n" + "="*50 + "\n")
    print(report)

if __name__ == "__main__":
    main()
