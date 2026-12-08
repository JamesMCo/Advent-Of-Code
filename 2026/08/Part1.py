#!/usr/bin/env python3

#Advent of Code
#2026 Day 8, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

def solve(puzzle_input: list[str]) -> str:
    seed: str = puzzle_input[0].split(": ")[1]
    start: int = int(puzzle_input[1].split(": ")[1])
    length: int = int(puzzle_input[2].split(": ")[1])

    string: str = seed
    n: int = 1
    while len(string) <= start + length:
        string = string + string[n-1:((n-1) * 2) + 1][::-1]
        n += 1

    return string[start - 1:start - 1 + length]

def main() -> tuple[str, str]:
    puzzle_input = util.read.as_lines()

    return "The password is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["Seed: abcde",
                                       "Password start: 60",
                                       "Password length: 8"]), "dceacbed")

if __name__ == "__main__":
    run(main)
