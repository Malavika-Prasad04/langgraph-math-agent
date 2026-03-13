import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from agents import (
    _apply_op, math_agent, parser_agent, result_agent,
    multiplication_agent, addition_agent, subtraction_agent,
    division_agent, power_agent,
)

def make_state(expression="", tokens=None, result=0.0, steps=None):
    return {
        "expression": expression,
        "tokens": tokens or [],
        "result": result,
        "steps": steps or [],
    }

def test_addition():
    state = make_state(tokens=["3", "+", "4"])
    assert _apply_op(state, "+")["tokens"] == ["7.0"]

def test_subtraction():
    state = make_state(tokens=["10", "-", "3"])
    assert _apply_op(state, "-")["tokens"] == ["7.0"]

def test_multiplication():
    state = make_state(tokens=["3", "*", "4"])
    assert _apply_op(state, "*")["tokens"] == ["12.0"]

def test_division():
    state = make_state(tokens=["10", "/", "2"])
    assert _apply_op(state, "/")["tokens"] == ["5.0"]

def test_power():
    state = make_state(tokens=["2", "^", "3"])
    assert _apply_op(state, "^")["tokens"] == ["8.0"]

def test_division_by_zero():
    state = make_state(expression="5/0", tokens=["5", "/", "0"])
    with pytest.raises(ValueError, match="Division by zero"):
        _apply_op(state, "/")

def test_no_mutation():
    original = ["3", "*", "4"]
    state = make_state(tokens=original)
    _apply_op(state, "*")
    assert state["tokens"] == ["3", "*", "4"]

def test_negative_operand():
    state = make_state(tokens=["5", "*", "-2"])
    assert _apply_op(state, "*")["tokens"] == ["-10.0"]

def test_parser_basic():
    state = make_state(expression="3 + 5")
    assert parser_agent(state)["tokens"] == ["3", "+", "5"]

def test_parser_negative():
    state = make_state(expression="-3 + 5")
    assert parser_agent(state)["tokens"] == ["-3", "+", "5"]

def test_parser_brackets():
    state = make_state(expression="(2+3)*4")
    tokens = parser_agent(state)["tokens"]
    assert "(" in tokens and ")" in tokens

def test_parser_unbalanced():
    with pytest.raises(ValueError, match="bracket"):
        parser_agent(make_state(expression="(2+3"))

def test_empty_expression():
    with pytest.raises(ValueError, match="empty"):
        math_agent(make_state(expression=""))

def test_invalid_characters():
    with pytest.raises(ValueError, match="Invalid"):
        math_agent(make_state(expression="3 + abc"))

def test_result_agent():
    state = make_state(tokens=["42.0"], steps=["3.0 + 39.0 = 42.0"])
    assert result_agent(state)["result"] == 42.0
