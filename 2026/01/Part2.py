#!/usr/bin/env python3

#Advent of Code
#2026 Day 1, Part 2
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from collections import Counter
from math import prod

def solve(puzzle_input: list[int]) -> int:
    return prod(n for n, _ in Counter(puzzle_input).most_common()[-3:])

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_int_list("\n")

    return "The product of the three least common IDs is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve([57,
                                       57,
                                       55,
                                       57,
                                       76,
                                       78,
                                       57,
                                       45,
                                       43,
                                       78,
                                       43,
                                       76,
                                       43,
                                       78,
                                       57,
                                       45,
                                       57,
                                       76,
                                       43,
                                       43,
                                       76]), 193050)

if __name__ == "__main__":
    run(main)
