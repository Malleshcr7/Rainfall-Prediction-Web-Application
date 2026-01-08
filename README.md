# Multi-Agent Travel Planner

This project implements a multi-agent system that plans, executes, searches, replans, evaluates, and provides a travel plan using the Google API.

## Agents

- **Planner**: Decomposes the user request into a plan.
- **Searcher**: Uses Google API to find information.
- **Evaluator**: Reviews the search results and decides if more information is needed.
- **Reporter**: Compiles the final plan.

## Usage

1. Set up your Google API Key in a `.env` file:
   ```
   GOOGLE_API_KEY=your_api_key
   GOOGLE_CX=your_custom_search_engine_id
   ```
2. Run the main script:
   ```bash
   python main.py "Plan a 3-day trip to Tokyo"
   ```
