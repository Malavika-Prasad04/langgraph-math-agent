# 🧮 LangGraph Math Agent

A multi-agent arithmetic evaluator built with LangGraph.
Each mathematical operation is handled by a dedicated agent,
orchestrated through a stateful graph that enforces full BODMAS precedence.

## Architecture
math_agent → parser_agent → planner_router → operator agents → result_agent

## Supported Input
- Integers and decimals: 3, 3.5
- Negative numbers: -3, 5 * -2
- Operators: + - * / ^
- Parentheses: (2+3)*4

## Quickstart
pip install -r requirements.txt
python main.py

## Run Tests
pip install pytest
pytest tests/ -v

## Project Structure
├── main.py
├── graph.py
├── agents.py
├── state.py
├── requirements.txt
└── tests/
    └── test_agents.py
