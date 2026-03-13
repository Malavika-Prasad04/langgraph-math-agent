import re
import operator
from state import MathState

OPS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "^": lambda a, b: a ** b,
}


def _apply_op(state: MathState, symbol: str) -> MathState:
    tokens = list(state["tokens"])
    i = tokens.index(symbol)
    a = float(tokens[i - 1])
    b = float(tokens[i + 1])

    if symbol == "/" and b == 0:
        raise ValueError(f"Division by zero in expression: '{state['expression']}'")

    if symbol == "^" and abs(b) > 300:
        raise ValueError(f"Exponent too large: {a}^{b} would overflow.")

    try:
        result = OPS[symbol](a, b)
    except OverflowError:
        raise ValueError(f"Result too large to compute: {a} {symbol} {b}")

    step = f"{a} {symbol} {b} = {result}"
    new_tokens = tokens[:i - 1] + [str(result)] + tokens[i + 2:]

    return {
        **state,
        "tokens": new_tokens,
        "expression": " ".join(new_tokens),
        "steps": state["steps"] + [step],
    }


def math_agent(state: MathState) -> MathState:
    expr = state["expression"].strip()

    if not expr:
        raise ValueError("Expression cannot be empty.")

    invalid = re.findall(r'[^\d\s\+\-\*\/\^\.\(\)]', expr)
    if invalid:
        raise ValueError(f"Invalid characters found: {set(invalid)}")

    print(f"\n🧮 Math Agent received: '{expr}'")
    return {**state, "expression": expr}


def parser_agent(state: MathState) -> MathState:
    expr = state["expression"].strip()

    balance = 0
    for ch in expr:
        if ch == "(": balance += 1
        if ch == ")": balance -= 1
        if balance < 0:
            raise ValueError(f"Unmatched closing bracket in: '{expr}'")
    if balance != 0:
        raise ValueError(f"Unmatched opening bracket in: '{expr}'")

    expr = re.sub(r'(?<![0-9.)])(?<![0-9.])-', '~', expr)
    raw_tokens = re.findall(r'~?\d+\.?\d*|~?\.\d+|\+|\-|\*|\/|\^|\(|\)', expr)
    tokens = [t.replace('~', '-') for t in raw_tokens]

    print(f"🔍 Parser tokens: {tokens}")
    return {**state, "tokens": tokens}


def parenthesis_agent(state: MathState) -> MathState:
    from main import run

    tokens = list(state["tokens"])

    open_i = None
    for i, t in enumerate(tokens):
        if t == "(":
            open_i = i
    close_i = tokens.index(")", open_i)

    if close_i == open_i + 1:
        raise ValueError("Empty brackets () are not allowed.")

    inner_tokens = tokens[open_i + 1: close_i]
    inner_expr = " ".join(inner_tokens)
    inner_result = run(inner_expr)

    new_tokens = tokens[:open_i] + [str(inner_result)] + tokens[close_i + 1:]

    return {
        **state,
        "tokens": new_tokens,
        "expression": " ".join(new_tokens),
        "steps": state["steps"] + [f"({inner_expr}) = {inner_result}"],
    }


def power_agent(state: MathState) -> MathState:
    return _apply_op(state, "^")

def multiplication_agent(state: MathState) -> MathState:
    return _apply_op(state, "*")

def division_agent(state: MathState) -> MathState:
    return _apply_op(state, "/")

def addition_agent(state: MathState) -> MathState:
    return _apply_op(state, "+")

def subtraction_agent(state: MathState) -> MathState:
    return _apply_op(state, "-")


def result_agent(state: MathState) -> MathState:
    if not state["tokens"]:
        raise ValueError("Expression could not be resolved — token list is empty.")
    if len(state["tokens"]) > 1:
        raise ValueError(f"Expression not fully resolved. Remaining tokens: {state['tokens']}")

    value = float(state["tokens"][0])

    print("\n📋 Step-by-step reasoning:")
    for i, step in enumerate(state["steps"], 1):
        print(f"   Step {i}: {step}")
    print(f"\n✅ Final Result: {value}")

    return {**state, "result": value}
