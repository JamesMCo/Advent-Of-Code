#!/usr/bin/env python3

#Advent of Code
#2026 Day 2, Part 2
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from collections import Counter

def solve(puzzle_input: str) -> int:
    distances: dict[str, dict[str, int]] = {}
    furthest_distances: dict[str, list[str]] = {}
    for i, from_waypoint in enumerate("roygbv"):
        distances[from_waypoint] = {}
        for j, to_waypoint in enumerate("roygbv"):
            distances[from_waypoint][to_waypoint] = j - i + (6 if j <= i else 0)
        furthest_distances[from_waypoint] = sorted(distances[from_waypoint].keys(), key=lambda to_waypoint: distances[from_waypoint][to_waypoint], reverse=True)

    instructions: Counter[str] = Counter(puzzle_input)
    current_waypoint: str = "r"
    total = 0
    while instructions.total() > 0:
        for candidate in furthest_distances[current_waypoint]:
            if instructions[candidate] > 0:
                total += distances[current_waypoint][candidate]
                instructions[candidate] -= 1
                current_waypoint = candidate
                break

    return total

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_string()

    return "The furthest distance the robot could travel is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve("rybryb"), 32)

    def test_ex2(self):
        return self.assertEqual(solve("vrvbvg"), 33)

    def test_ex3(self):
        return self.assertEqual(solve("groovyyoyo"), 55)

    def test_ex4(self):
        return self.assertEqual(solve("roygbvroygbvroygbv"), 103)

if __name__ == "__main__":
    run(main)
