#!/usr/bin/env python3

#Advent of Code
#2026 Day 2, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

def solve(puzzle_input: str) -> int:
    distances: dict[str, dict[str, int]] = {}
    for i, from_waypoint in enumerate("roygbv"):
        distances[from_waypoint] = {}
        for j, to_waypoint in enumerate("roygbv"):
            distances[from_waypoint][to_waypoint] = j - i + (6 if j <= i else 0)

    return sum(distances[from_waypoint][to_waypoint] for from_waypoint, to_waypoint in zip("r" + puzzle_input, puzzle_input))

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_string()

    return "The distance the robot would travel is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve("obbvb"), 16)

    def test_ex2(self):
        return self.assertEqual(solve("roygbv"), 11)

    def test_ex3(self):
        return self.assertEqual(solve("vbgyor"), 30)

    def test_ex4(self):
        return self.assertEqual(solve("vvvvvv"), 35)

if __name__ == "__main__":
    run(main)
