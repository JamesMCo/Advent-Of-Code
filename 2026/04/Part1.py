#!/usr/bin/env python3

#Advent of Code
#2026 Day 4, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from itertools import cycle
from typing import Iterator

def solve(puzzle_input: list[str]) -> int:
    def test_instructions(barcode: str, instructions: str) -> bool:
        return all(actual == "?" or actual == generated for actual, generated in zip(barcode, cycle(instructions)))

    def generate_instructions(barcode: str, length: int) -> Iterator[str]:
        if length == 1:
            if barcode[0] == "?":
                yield from "roygbv"
            else:
                yield barcode[0]
        else:
            for all_instructions_but_last in generate_instructions(barcode, length - 1):
                if barcode[length - 1] == "?":
                    yield from [all_instructions_but_last + last for last in "roygbv"]
                else:
                    yield all_instructions_but_last + barcode[length - 1]

    def find_shortest_instructions(barcode: str) -> int:
        for length in range(1, len(barcode) + 1):
            if any(test_instructions(barcode, candidate_instructions) for candidate_instructions in generate_instructions(barcode, length)):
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
