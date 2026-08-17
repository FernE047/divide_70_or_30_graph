import math
from collections.abc import Callable
from pathlib import Path
from typing import TypedDict

OUT_PATH = Path("out")
COLORS: list[str] = [
    "#ff00ff",
    "#ff0000",
    "#ffff00",
    "#00ff00",
    "#00ffff",
    "#0000ff",
]


def rule_nodes(start: int = 0, end: int = 100) -> str:
    class RuleData(TypedDict):
        color: str
        mult: float
        offset: float
        processor: Callable[[float], int]

    rules: list[RuleData] = [
        {"color": COLORS[1], "mult": 3 / 10, "offset": 0, "processor": math.floor},
        {"color": COLORS[3], "mult": 7 / 10, "offset": 0, "processor": math.ceil},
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


def board_graph(
    board_spaces: int, is_cyclical: bool = False, goes_back: bool = False
) -> str:  # to simulate a board game using a d6
    graph = ""
    for number in range(board_spaces + 1):
        for dice_roll in range(1, 7):
            result = number + dice_roll
            if is_cyclical:
                result = result % board_spaces
            elif goes_back and number != 100:
                result = 2 * board_spaces - result
            else:
                result = board_spaces
            graph += f'    {number} -> {result} [color="{COLORS[dice_roll - 1]}"];\n'
    return graph


def snake_and_ladders(board_spaces: int, special_tiles: dict[int, int] | None = None) -> str:
    if special_tiles is None:
        special_tiles = {
            1: 38,
            4: 14,
            8: 30,
            21: 42,
            28: 76,
            32: 10,
            36: 6,
            48: 26,
            50: 67,
            62: 18,
            71: 92,
            80: 99,
            88: 24,
            95: 56,
            97: 78,
        }
    graph = ""
    for number in range(board_spaces + 1):
        if number in special_tiles:
            continue
        if number == board_spaces:
            continue
        for dice_roll in range(1, 7):
            result = number + dice_roll
            if result > board_spaces:
                result = 2 * board_spaces - result
            if result in special_tiles:
                result = special_tiles[result]
            graph += f'    {number} -> {result} [color="{COLORS[dice_roll - 1]}"];\n'
    return graph


def make_graph(nodes: str) -> str:
    graph: str = """digraph G {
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
    nodes = snake_and_ladders(100)
    graph = make_graph(nodes)
    qtd = len([a for a in OUT_PATH.iterdir()])
    with open(OUT_PATH / f"output_{qtd}.dot", "w") as file:
        file.write(graph)


if __name__ == "__main__":
    main()
