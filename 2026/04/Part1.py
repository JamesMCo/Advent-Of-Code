#!/usr/bin/env python3

#Advent of Code
#2026 Day 4, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from itertools import batched, zip_longest

def solve(puzzle_input: list[str]) -> int:
    def find_shortest_instructions(barcode: str) -> int:
        for length in range(1, len(barcode) + 1):
            if all(
                    # Check that each position in each subset only has one required instruction,
                    # or is illegible and will accept any
                    len(set(position) - {"?"}) <= 1
                    # Split the barcode in to subsets of the needed length, and group them by position in the subset
                    # (e.g. "ABCDEF" of length 2 becomes "ACE" and "BDF")
                    for position in zip_longest(*batched(barcode, length), fillvalue="?")
            ):
                return length
        # Shouldn't be possible - max length would mean describing the barcode exactly from start to finish
        raise RuntimeError(f"Unable to find matching instructions of any length for barcode: {barcode}")

    return sum(map(find_shortest_instructions, puzzle_input))

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_lines()

    return "The total number of required instructions is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["rgbrgbrgbr",
                                       "?rv",
                                       "o??v???y",
                                       "??bg?v??",
                                       "??b?????",
                                       "???"]), 16)

if __name__ == "__main__":
    run(main)
