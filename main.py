from graph import build_graph
from state import MathState

graph = build_graph()


def run(expression: str) -> float:
    initial_state: MathState = {
        "expression": expression,
        "tokens": [],
        "result": 0.0,
        "steps": [],
    }
    try:
        final_state = graph.invoke(initial_state)
        return final_state["result"]
    except ValueError as e:
        print(f"❌ Error: {e}")
        return None
    except OverflowError:
        print(f"❌ Error: Result too large to compute.")
        return None
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return None
