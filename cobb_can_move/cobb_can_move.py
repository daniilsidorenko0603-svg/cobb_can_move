"""Cobb Can Move — консольная игра-лабиринт."""

from dataclasses import dataclass
from enum import Enum
from typing import Optional, Tuple


class Cell(Enum):
    FLOOR = "."
    WALL  = "#"
    GOAL  = "G"


class Direction(Enum):
    UP    = (-1, 0)
    DOWN  = ( 1, 0)
    LEFT  = ( 0, -1)
    RIGHT = ( 0,  1)


@dataclass(frozen=True)
class GameState:
    grid:  Tuple[Tuple[Cell, ...], ...]
    cobb:  Tuple[int, int]
    moves: int = 0
    won:   bool = False


RAW_MAP = [
    "#######",
    "#C....#",
    "#.###.#",
    "#.#G#.#",
    "#.#.#.#",
    "#.....#",
    "#######",
]


def _parse_map(rows):
    grid, start = [], None
    for r, line in enumerate(rows):
        row = []
        for c, ch in enumerate(line):
            if ch == "#":
                row.append(Cell.WALL)
            elif ch == "G":
                row.append(Cell.GOAL)
            else:
                row.append(Cell.FLOOR)
            if ch == "C":
                start = (r, c)
        grid.append(tuple(row))
    return tuple(grid), start


_INITIAL_GRID, _INITIAL_POS = _parse_map(RAW_MAP)
INITIAL_STATE = GameState(grid=_INITIAL_GRID, cobb=_INITIAL_POS)


def move(state: GameState, direction: Direction) -> GameState:
    if state.won:
        return state
    dr, dc = direction.value
    r, c = state.cobb
    nr, nc = r + dr, c + dc
    rows, cols = len(state.grid), len(state.grid[0])
    if not (0 <= nr < rows and 0 <= nc < cols):
        return state
    cell = state.grid[nr][nc]
    if cell is Cell.WALL:
        return state
    return GameState(
        grid=state.grid,
        cobb=(nr, nc),
        moves=state.moves + 1,
        won=(cell is Cell.GOAL),
    )


def render(state: GameState) -> str:
    cr, cc = state.cobb
    lines = []
    for r, row in enumerate(state.grid):
        chars = []
        for c, cell in enumerate(row):
            chars.append("C" if (r, c) == (cr, cc) else cell.value)
        lines.append("".join(chars))
    return "\n".join(lines)


_INPUT_MAP = {
    "w": Direction.UP,
    "a": Direction.LEFT,
    "s": Direction.DOWN,
    "d": Direction.RIGHT,
}


def parse_input(raw: str) -> Tuple[str, Optional[Direction]]:
    s = raw.strip().lower()
    if s in _INPUT_MAP:
        return ("move", _INPUT_MAP[s])
    if s == "r":
        return ("restart", None)
    if s == "q":
        return ("quit", None)
    return ("unknown", None)


def game_loop(state: GameState) -> None:
    while True:
        print(render(state))
        print(f"Ходов: {state.moves}")
        if state.won:
            print("🎉 Победа! Cobb достиг цели.")
            print("Введите r для рестарта или q для выхода.")
        else:
            print("w/a/s/d — движение, r — рестарт, q — выход")
        try:
            raw = input("> ")
        except EOFError:
            print()
            return
        kind, arg = parse_input(raw)
        if kind == "move":
            state = move(state, arg)
        elif kind == "restart":
            print("Рестарт...")
            state = INITIAL_STATE
        elif kind == "quit":
            print("Выход.")
            return
        else:
            print("Неизвестная команда. Попробуйте снова.")


def main() -> None:
    game_loop(INITIAL_STATE)


if __name__ == "__main__":
    main()