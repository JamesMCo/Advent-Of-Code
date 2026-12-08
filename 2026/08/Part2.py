#!/usr/bin/env python3

#Advent of Code
#2026 Day 8, Part 2
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from functools import cache

# Solution based on hints from the subreddit (https://www.reddit.com/r/adventofcode/comments/1yftwup/) and a Discord group chat,
# though I had worked out roughly what the idea should be (work backwards from the desired index to the seed)
# mostly struggling on specifics around how to accomplish that goal

def solve(puzzle_input: list[str]) -> str:
    seed: str = puzzle_input[0].split(": ")[1]
    start: int = int(puzzle_input[1].split(": ")[1]) + 100_000_000_000_000
    length: int = int(puzzle_input[2].split(": ")[1])

    # Generate the start and end points of the ranges covered by each step
    #
    # Destination:
    # Step 0: start = 0,                              length = length of the seed (0 -> 4, for the example)
    # Step 1: start = length of the seed,             length = 1                  (5)
    # Step 2: start = length of the seed + 1,         length = 2                  (6 -> 7)
    # Step 3: start = length of the seed + 1 + 2,     length = 3                  (8 -> 10)
    # Step 4: start = length of the seed + 1 + 2 + 3, length = 4                  (11 -> 14)
    #
    # Generalised for step 1+:
    #   start  = length of the seed + triangular number at position (step - 1)
    #            len(seed) + int((step-1) * step * 0.5)
    #   length = step
    #
    # Origin:
    # The substring from which that step was copied starts at step - 1, and has the same length as the destination (step)
    steps: list[tuple[int, int, int, int]] = [(0, len(seed), 0, len(seed))]
    def generate_steps():
        step = 1
        while True:
            origin_range_start: int      = step - 1
            origin_range_end: int        = origin_range_start + step
            destination_range_start: int = len(seed) + int((step-1) * step * 0.5)
            destination_range_end: int   = destination_range_start + step

            steps.append((origin_range_start, origin_range_end, destination_range_start, destination_range_end))
            if destination_range_end >= start + length:
                break
            else:
                step += 1
    generate_steps()

    @cache
    def find_char(i: int) -> str:
        # print(f"Looking for char at {i}")
        """Finds the character in the expanded string at position i."""
        if i < len(seed):
            return seed[i]

        # Find the destination range that contains i
        for origin_range_start, origin_range_end, destination_range_start, destination_range_end in steps:
            if destination_range_start <= i < destination_range_end:
#                 print(f"  {destination_range_start} <= {i} < {destination_range_end}")

                # Find the index within the origin range corresponding to i
                origin_i: int = origin_range_end - 1 - (i - destination_range_start)
#                 print(f"  origin i = {origin_i}")

                # Recurse to find the character at origin_i
                return find_char(origin_i)

    return "".join(map(find_char, range(start - 1, start - 1 + length)))

def main() -> tuple[str, str]:
    puzzle_input = util.read.as_lines()

    return "The password is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["Seed: abcde",
                                       "Password start: 60",
                                       "Password length: 8"]), "edebcaac")

if __name__ == "__main__":
    run(main, skip_repeated_runs_on_ci=True)
