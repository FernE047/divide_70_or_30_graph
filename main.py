import math
from collections.abc import Callable
from pathlib import Path
from typing import TypedDict

OUT_PATH = Path("out")

class RuleData(TypedDict):
    color: str
    mult: float
    div: float
    offset: float
    processor: Callable[[float], int]


RULES: list[RuleData] = [
    {"color": "red", "mult": 30, "div": 100, "offset": 0, "processor": math.floor},
    {"color": "#00ff00", "mult": 70, "div": 100, "offset": 0, "processor": math.ceil},
]


def make_graph(rules: list[RuleData], start: int = 0, end: int = 100) -> str:
    graph = """digraph G {
    bgcolor="#4c4e6a"
    node [
        style="filled"
        fillcolor="#313244"
        fontcolor="white"
    ]
    """
    for number in range(start, end + 1):
        for rule in rules:
            value = float(number)
            value *= rule["mult"]
            value /= rule["div"]
            value += rule["offset"]
            result = rule["processor"](value)
            graph += f'    {number} -> {result} [color="{rule["color"]}"];\n'
    graph += "}"
    return graph

def main() -> None:
    graph = make_graph(RULES, 0, 100)
    qtd = len([a for a in OUT_PATH.iterdir()])
    with open(OUT_PATH / f"output_{qtd}.dot", "w") as file:
        file.write(graph)

if __name__ == "__main__":
    main()
