from typing import TypedDict, List


class MathState(TypedDict):
    """
    Shared data structure that flows between all nodes in the graph.
    Every agent receives this as input and returns an updated copy.
    Never mutate this in-place — always return {**state, ...}.
    """
    expression: str       # raw input string e.g. "3 + 5 * 2"
    tokens: List[str]     # tokenised form e.g. ['3', '+', '5', '*', '2']
    result: float         # final computed answer (set by result_agent)
    steps: List[str]      # audit trail e.g. ['3.0 * 2.0 = 6.0', ...]
