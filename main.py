import math
from collections.abc import Callable
from pathlib import Path
from typing import TypedDict

OUT_PATH = Path("out")

def rule_nodes(start: int = 0, end: int = 100) -> str:
    class RuleData(TypedDict):
        color: str
        mult: float
        offset: float
        processor: Callable[[float], int]
    rules: list[RuleData] = [
        {"color": "red", "mult": 3/10, "offset": 0, "processor": math.floor},
        {"color": "#00ff00", "mult": 7/10, "offset": 0, "processor": math.ceil},
    ]
    graph = ""
    for number in range(start, end + 1):
        for rule in rules:
            value = float(number)
            value *= rule["mult"]
            value += rule["offset"]
            result = rule["processor"](value)
            graph += f'    {number} -> {result} [color="{rule["color"]}"];\n'
    return graph


def make_graph(nodes: str) -> str:
    graph:str = """digraph G {
    bgcolor="#4c4e6a"
    node [
        style="filled"
        fillcolor="#313244"
        fontcolor="white"
    ]
    """
    graph += nodes
    graph += "}"
    return graph

def main() -> None:
    nodes = rule_nodes(0,100)
    graph = make_graph(nodes)
    qtd = len([a for a in OUT_PATH.iterdir()])
    with open(OUT_PATH / f"output_{qtd}.dot", "w") as file:
        file.write(graph)

if __name__ == "__main__":
    main()
