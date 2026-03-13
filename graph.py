from langgraph.graph import StateGraph, END
from state import MathState
from agents import (
    math_agent, parser_agent, parenthesis_agent,
    power_agent, multiplication_agent, division_agent,
    addition_agent, subtraction_agent, result_agent,
)


def planner_router(state: MathState) -> str:
    tokens = state["tokens"]

    if "(" in tokens:
        return "parenthesis_agent"

    for symbol, target in [
        ("^", "power_agent"),
        ("*", "multiplication_agent"),
        ("/", "division_agent"),
        ("+", "addition_agent"),
        ("-", "subtraction_agent"),
    ]:
        if symbol in tokens:
            return target

    return "result_agent"


def build_graph() -> StateGraph:
    builder = StateGraph(MathState)

    for name, fn in [
        ("math_agent",           math_agent),
        ("parser_agent",         parser_agent),
        ("parenthesis_agent",    parenthesis_agent),
        ("multiplication_agent", multiplication_agent),
        ("addition_agent",       addition_agent),
        ("subtraction_agent",    subtraction_agent),
        ("division_agent",       division_agent),
        ("power_agent",          power_agent),
        ("result_agent",         result_agent),
    ]:
        builder.add_node(name, fn)

    builder.set_entry_point("math_agent")
    builder.add_edge("math_agent", "parser_agent")
    builder.add_edge("result_agent", END)

    for agent in [
        "parser_agent",
        "parenthesis_agent",
        "multiplication_agent",
        "addition_agent",
        "subtraction_agent",
        "division_agent",
        "power_agent",
    ]:
        builder.add_conditional_edges(agent, planner_router)

    return builder.compile()
