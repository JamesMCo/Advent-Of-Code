#!/usr/bin/env python3

#Advent of Code
#2026 Day 3, Part 2
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from itertools import combinations

def solve(puzzle_input: list[str]) -> int:
    trees: set[tuple[int, int]] = set()

    for y, row in enumerate(puzzle_input):
        for x, col in enumerate(row):
            if col == "#":
                trees.add((x, y))

    def sorted_square(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int], d: tuple[int, int]) -> tuple[tuple[int, int], tuple[int, int], tuple[int, int], tuple[int, int]]:
        sorted_elems: list[tuple[int, int]] = sorted([a, b, c, d])
        return sorted_elems[0], sorted_elems[1], sorted_elems[2], sorted_elems[3]

    squares: set[tuple[tuple[int, int], tuple[int, int], tuple[int, int], tuple[int, int]]] = set()

    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx = x2 - x1
        dy = y2 - y1

        if (x1 - dy, y1 + dx) in trees and (x1 + dx - dy, y1 + dx + dy) in trees:
            squares.add(sorted_square(
                (x1, y1),
                (x2, y2),
                (x1 - dy, y1 + dx),
                (x1 + dx - dy, y1 + dx + dy)
            ))

        if (x1 + dy, y1 - dx) in trees and (x1 + dx + dy, y1 - dx + dy) in trees:
            squares.add(sorted_square(
                (x1, y1),
                (x2, y2),
                (x1 + dy, y1 - dx),
                (x1 + dx + dy, y1 - dx + dy)
            ))

    return len(squares)

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_lines()

    return "The number of squares the map contains is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["#...#",
                                       ".....",
                                       ".....",
                                       ".....",
                                       "#...#"]), 1)

    def test_ex2(self):
        return self.assertEqual(solve([".#...",
                                       "....#",
                                       ".....",
                                       "#....",
                                       "...#."]), 1)

    def test_ex3(self):
        return self.assertEqual(solve(["..#..",
                                       ".....",
                                       "#...#",
                                       ".....",
                                       "..#.."]), 1)

    def test_ex4(self):
        return self.assertEqual(solve(["....#..",
                                       ".......",
                                       "#......",
                                       ".......",
                                       "......#",
                                       ".......",
                                       "..#...."]), 1)

    def test_ex5(self):
        return self.assertEqual(solve(["#..#..#",
                                       ".......",
                                       ".......",
                                       "#..#..#",
                                       ".......",
                                       ".......",
                                       "#..#..#"]), 6)

    def test_ex6(self):
        return self.assertEqual(solve(["..#....",
                                       "....#..",
                                       ".#....#",
                                       "...#...",
                                       "#....#.",
                                       "..#....",
                                       "....#.."]), 6)

    def test_ex7(self):
        return self.assertEqual(solve(["#.###",
                                       ".##.#",
                                       "##.##",
                                       ".#.#.",
                                       ".##.#"]), 5)

    def test_ex8(self):
        return self.assertEqual(solve(["#######",
                                       "#######",
                                       "#######",
                                       "#######",
                                       "#######",
                                       "#######",
                                       "#######"]), 196)

if __name__ == "__main__":
    run(main)
