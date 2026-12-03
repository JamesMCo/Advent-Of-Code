#!/usr/bin/env python3

#Advent of Code
#2026 Day 3, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

def solve(puzzle_input: list[str]) -> int:
    trees: set[tuple[int, int]] = set()
    squares: int = 0

    for y, row in enumerate(puzzle_input):
        for x, col in enumerate(row):
            if col == "#":
                trees.add((x, y))

                # Search for top left corners
                tl_x = x - 1
                tl_y = y - 1
                while tl_x >= 0 and tl_y >= 0:
                    if (tl_x, tl_y) in trees and (x, tl_y) in trees and (tl_x, y) in trees:
                        squares += 1
                    tl_x -= 1
                    tl_y -= 1

    return squares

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
        return self.assertEqual(solve([".#..#",
                                       ".....",
                                       ".....",
                                       ".#..#",
                                       "....."]), 1)

    def test_ex3(self):
        return self.assertEqual(solve([".....",
                                       ".....",
                                       ".##..",
                                       ".##..",
                                       "....."]), 1)

    def test_ex4(self):
        return self.assertEqual(solve(["#.###",
                                       ".##.#",
                                       "##.##",
                                       ".#.#.",
                                       ".##.#"]), 1)

    def test_ex5(self):
        return self.assertEqual(solve(["#..#",
                                       ".##.",
                                       ".##.",
                                       "#..#"]), 2)

    def test_ex6(self):
        return self.assertEqual(solve(["#...#",
                                       ".....",
                                       "..#.#",
                                       ".....",
                                       "#.#.#"]), 2)

    def test_ex7(self):
        return self.assertEqual(solve(["#...#..",
                                       ".......",
                                       "..#...#",
                                       ".......",
                                       "#...#..",
                                       ".......",
                                       "..#...#"]), 2)

    def test_ex8(self):
        return self.assertEqual(solve([".##..",
                                       ".##.#",
                                       ".....",
                                       "#.##.",
                                       "..##."]), 2)

    def test_ex9(self):
        return self.assertEqual(solve(["#.#.#",
                                       ".....",
                                       "#.#.#",
                                       ".....",
                                       "#.#.#"]), 5)

    def test_ex10(self):
        return self.assertEqual(solve(["#####",
                                       "#####",
                                       "#####",
                                       "#####",
                                       "#####"]), 30)

if __name__ == "__main__":
    run(main)
