#!/usr/bin/env python3

#Advent of Code
#2026 Day 4, Part 2
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from itertools import batched, zip_longest

def solve(puzzle_input: list[str]) -> int:
    def find_shortest_instructions(barcode: str) -> int:
        for length in range(1, len(barcode) + 1):
            subsets: list[str] = list(batched(barcode, length))
            requirements = [set(position) - {"?"} for position in zip_longest(*subsets, fillvalue="?")]
            if all(len(position) <= 1 for position in requirements):
                return length
        # Shouldn't be possible - max length would mean describing the barcode exactly from start to finish
        raise RuntimeError(f"Unable to find matching instructions of any length for barcode: {barcode}")

    return find_shortest_instructions("".join(puzzle_input))

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_lines()

    return "The fewest number of required instructions is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["rro??",
                                       "?g",
                                       "?g???",
                                       "??r?????",
                                       "??g?",
                                       "??",
                                       "yy?v?o",
                                       "???v",
                                       "b?g??",
                                       "?y??v?or",
                                       "????r?o",
                                       "??",
                                       "?????",
                                       "?r??v?r"]), 16)

if __name__ == "__main__":
    run(main)
