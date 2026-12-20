import ast
import operator
from langchain.tools import tool


_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def _safe_calculate(node):
    """Evaluate a limited arithmetic expression without using eval()."""
    if isinstance(node, ast.Expression):
        return _safe_calculate(node.body)

    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value

    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPERATORS:
        left = _safe_calculate(node.left)
        right = _safe_calculate(node.right)
        return _ALLOWED_OPERATORS[type(node.op)](left, right)

    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPERATORS:
        return _ALLOWED_OPERATORS[type(node.op)](_safe_calculate(node.operand))

    raise ValueError("Only basic arithmetic expressions are supported.")


@tool
def calculator(expression: str) -> str:
    """Calculate a basic arithmetic expression such as '100 + 200' or '25 * 4'."""
    try:
        tree = ast.parse(expression, mode="eval")
        result = _safe_calculate(tree)
        return str(result)
    except Exception as error:
        return f"Could not calculate that expression: {error}"


@tool
def get_capital(country: str) -> str:
    """Find the capital city for a country in the built-in sample list."""
    capitals = {
        "india": "New Delhi",
        "japan": "Tokyo",
        "france": "Paris",
        "germany": "Berlin",
        "italy": "Rome",
        "canada": "Ottawa",
        "australia": "Canberra",
    }
    return capitals.get(country.strip().lower(), f"I don't have {country} in my sample list.")


@tool
def word_counter(text: str) -> str:
    """Count the number of words in a piece of text."""
    count = len(text.split())
    return f"The text contains {count} word(s)."


@tool
def celsius_to_fahrenheit(celsius: float) -> str:
    """Convert a temperature from degrees Celsius to degrees Fahrenheit."""
    fahrenheit = (float(celsius) * 9 / 5) + 32
    return f"{celsius}°C is {fahrenheit:.2f}°F."
