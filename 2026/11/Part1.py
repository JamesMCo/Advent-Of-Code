#!/usr/bin/env python3

#Advent of Code
#2026 Day 11, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from functools import reduce
import re

def solve(puzzle_input: list[str]) -> int:
    addition_pattern: re.Pattern = re.compile(r"acc = acc \+ (-?\d+)(?: if acc ([<>]) (-?\d+))?")
    subtraction_pattern: re.Pattern = re.compile(r"acc = (-?\d+) - acc(?: if acc ([<>]) (-?\d+))?")

    def execute(acc: int, instruction: str) -> int:
        if pattern := addition_pattern.fullmatch(instruction):
            match pattern.group(2):
                case "<": return acc + int(pattern.group(1)) if acc < int(pattern.group(3)) else acc
                case ">": return acc + int(pattern.group(1)) if acc > int(pattern.group(3)) else acc
                case _: return acc + int(pattern.group(1))
        elif pattern := subtraction_pattern.fullmatch(instruction):
            match pattern.group(2):
                case "<": return int(pattern.group(1)) - acc if acc < int(pattern.group(3)) else acc
                case ">": return int(pattern.group(1)) - acc if acc > int(pattern.group(3)) else acc
                case _: return int(pattern.group(1)) - acc
        else:
            raise RuntimeError(f"Invalid instruction encountered: {instruction}")

    return reduce(execute, puzzle_input, 2026)

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_lines()

    return "The location ID the logistics software reports for item number 2026 is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["acc = acc + 48 if acc < 460",
                                       "acc = 1538 - acc",
                                       "acc = 2109 - acc if acc > 1055",
                                       "acc = acc + 513",
                                       "acc = acc + -8 if acc > 1554",
                                       "acc = 3937 - acc",
                                       "acc = 4773 - acc if acc > 2385",
                                       "acc = acc + 1 if acc > 2380",
                                       "acc = 4765 - acc if acc < 2382",
                                       "acc = acc + -1 if acc < 2384",
                                       "acc = 4769 - acc if acc < 2385",
                                       "acc = acc + -359"]), 3545)

if __name__ == "__main__":
    run(main)
