"""Юнит-тесты чистой логики. Запуск: python -m unittest discover tests"""

import unittest

from cobb_can_move import (
    INITIAL_STATE,
    Cell,
    Direction,
    move,
    parse_input,
    render,
)


class TestMove(unittest.TestCase):
    def test_wall_blocks(self):
        s = move(INITIAL_STATE, Direction.UP)
        self.assertEqual(s.cobb, (1, 1))
        self.assertEqual(s.moves, 0)

    def test_floor_step(self):
        s = move(INITIAL_STATE, Direction.RIGHT)
        self.assertEqual(s.cobb, (1, 2))
        self.assertEqual(s.moves, 1)

    def test_win_on_goal(self):
        s = INITIAL_STATE
        for d in [Direction.RIGHT, Direction.RIGHT, Direction.DOWN,
                  Direction.DOWN, Direction.DOWN, Direction.DOWN,
                  Direction.RIGHT, Direction.RIGHT, Direction.UP,
                  Direction.UP]:
            s = move(s, d)
        self.assertTrue(s.won)
        self.assertEqual(s.grid[s.cobb[0]][s.cobb[1]], Cell.GOAL)

    def test_no_move_after_win(self):
        s = INITIAL_STATE
        for d in [Direction.RIGHT, Direction.RIGHT, Direction.DOWN,
                  Direction.DOWN, Direction.DOWN, Direction.DOWN,
                  Direction.RIGHT, Direction.RIGHT, Direction.UP,
                  Direction.UP]:
            s = move(s, d)
        self.assertEqual(move(s, Direction.RIGHT), s)


class TestRender(unittest.TestCase):
    def test_cobb_marker(self):
        out = render(INITIAL_STATE)
        self.assertEqual(out.count("C"), 1)
        self.assertEqual(len(out.splitlines()), 7)


class TestParse(unittest.TestCase):
    def test_moves(self):
        self.assertEqual(parse_input("w")[0], "move")
        self.assertEqual(parse_input(" D ")[1], Direction.RIGHT)

    def test_controls(self):
        self.assertEqual(parse_input("r")[0], "restart")
        self.assertEqual(parse_input("q")[0], "quit")
        self.assertEqual(parse_input("x")[0], "unknown")


if __name__ == "__main__":
    unittest.main()