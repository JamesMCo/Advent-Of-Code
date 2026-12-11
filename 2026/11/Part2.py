#!/usr/bin/env python3

#Advent of Code
#2026 Day 11, Part 2
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from functools import reduce
from math import inf
import re

def solve(puzzle_input: list[str], target=2026) -> int:
    raise RuntimeError("Solution does not (yet) work")
    # ... but I think the idea's there!
    #
    # Start with a range covering all integers. There's only one way to reach each of these (starting on that number) so give it a count of 1.
    # For each instruction, look at how that transforms every range we currently have.
    #   For unconditional instructions, this just changes the bounds of the existing range.
    #   For conditional instructions, this creates two new ranges:
    #   - If the conditional falls entirely outside the range, then it's either the same as unconditional (bounds change as if there wasn't a condition) or doesn't change at all (because all values fail the conditional)
    #   - If the conditional falls within the range, then it creates two ranges: one for the range that fails the conditional, and one for the range that passes the conditional (as above)
    #   Then normalise the ranges, simplifying the ranges where possible and adding together the counts for overlapping subranges
    # The solution is then the sum of the counts for regions that contain the target, 2026.
    #
    # Based on this comment on the subreddit from /u/therealryan (https://www.reddit.com/r/adventofcode/comments/1yieqyt/comment/19tz031x6649w/) I tried validating the counts against the part 1 solution. These all pass,
    # but the part 2 solution is still too high. Shucks.

    addition_pattern: re.Pattern = re.compile(r"acc = acc \+ (-?\d+)(?: if acc ([<>]) (-?\d+))?")
    subtraction_pattern: re.Pattern = re.compile(r"acc = (-?\d+) - acc(?: if acc ([<>]) (-?\d+))?")

    def normalise(ranges: list[tuple[int, int, int]]) -> list[tuple[int, int, int]]:
        # print(f"normalise({ranges=})",end="")
        output: list[tuple[int, int, int]] = []

        # Sort the ranges (first ascending by min, then ascending by max if needed)
        ranges.sort()
        i = 0
        while i + 1 < len(ranges):
            if ranges[i][0] <= ranges[i + 1][0] <= ranges[i][1]:
                # There is an overlap between the two ranges - there are five possible overlaps:
                if ranges[i][0] == ranges[i + 1][0] and ranges[i][1] == ranges[i + 1][1]:
                    # The two ranges are the exact same:
                    # -----#=====#-----
                    # -----#=====#-----
                    # Output:
                    # -----#=====#-----
                    output.append((ranges[i][0], ranges[i][1], ranges[i][2] + ranges[i + 1][2]))
                elif ranges[i][0] == ranges[i + 1][0] and ranges[i][1] < ranges[i + 1][1]:
                    # The two ranges start at the same point, but end at different points:
                    # -----#=====#-----
                    # -----#========#--
                    # Output:
                    # -----#=====#-----
                    # ------------#=#--
                    output.append((ranges[i][0], ranges[i][1], ranges[i][2] + ranges[i + 1][2]))
                    output.append((ranges[i][1] + 1, ranges[i + 1][1], ranges[i + 1][2]))
                elif ranges[i][0] < ranges[i + 1][0] and ranges[i + 1][1] < ranges[i][1]:
                    # The two ranges start at different points, and the latter ends before the former:
                    # -----#=====#-----
                    # -------#=#-------
                    # Output:
                    # -----##----------
                    # -------#=#-------
                    # ----------##-----
                    output.append((ranges[i][0], ranges[i + 1][0] - 1, ranges[i][2]))
                    output.append((ranges[i + 1][0], ranges[i + 1][1], ranges[i][2] + ranges[i + 1][2]))
                    output.append((ranges[i + 1][1] + 1, ranges[i][1], ranges[i][2]))
                elif ranges[i][0] < ranges[i + 1][0] and ranges[i][1] == ranges[i + 1][1]:
                    # The two ranges start at different points, but end at the same point:
                    # -----#=====#-----
                    # -------#===#-----
                    # Output:
                    # -----##----------
                    # -------#===#-----
                    output.append((ranges[i][0], ranges[i + 1][0] - 1, ranges[i][2]))
                    output.append((ranges[i + 1][0], ranges[i + 1][1], ranges[i][2] + ranges[i + 1][2]))
                elif ranges[i][0] < ranges[i + 1][0] and ranges[i][1] < ranges[i + 1][1]:
                    # The two ranges start at different points, and the latter ends after the former:
                    # -----#=====#-----
                    # -------#======#--
                    # Output:
                    # -----##----------
                    # -------#===#-----
                    # ------------#=#--
                    output.append((ranges[i][0], ranges[i + 1][0] - 1, ranges[i][2]))
                    output.append((ranges[i + 1][0], ranges[i][1], ranges[i][2] + ranges[i + 1][2]))
                    output.append((ranges[i][1] + 1, ranges[i + 1][1], ranges[i][2]))
                i += 2
            else:
                # There is no overlap between the two ranges
                output.append(ranges[i])
                i += 1
        if i == len(ranges) - 1:
            output.append(ranges[i])

        # print(f" = {output}")
        return output

    # min, max, count
    current_ranges: list[tuple[int, int, int]] = [(-inf, inf, 1)]

    for instruction in puzzle_input:
        # print(instruction)
        new_ranges: list[tuple[int, int, int]] = []
        if pattern := addition_pattern.fullmatch(instruction):
            operand = int(pattern.group(1))
            match pattern.group(2):
                case "<":
                    threshold = int(pattern.group(3))
                    for range_min, range_max, count in current_ranges:
                        if range_max < threshold:
                            new_ranges.append((range_min + operand, range_max + operand, count))
                            # print(new_ranges[-1:])
                        elif range_min < threshold:
                            new_ranges.append((range_min + operand, (threshold - 1) + operand, count))
                            new_ranges.append((threshold, range_max, count))
#                             print(new_ranges[-2:])
                        else:
                            new_ranges.append((range_min, range_max, count))
#                             print(new_ranges[-1:])
                case ">":
                    threshold = int(pattern.group(3))
                    for range_min, range_max, count in current_ranges:
                        if range_min > threshold:
                            new_ranges.append((range_min + operand, range_max + operand, count))
#                             print(new_ranges[-1:])
                        elif range_max > threshold:
                            new_ranges.append((range_min, threshold, count))
                            new_ranges.append(((threshold + 1) + operand, range_max + operand, count))
#                             print(new_ranges[-2:])
                        else:
                            new_ranges.append((range_min, range_max, count))
#                             print(new_ranges[-1:])
                case _:
                    for range_min, range_max, count in current_ranges:
                        new_ranges.append((range_min + operand, range_max + operand, count))
#                         print(new_ranges[-1:])
        elif pattern := subtraction_pattern.fullmatch(instruction):
            operand = int(pattern.group(1))
            match pattern.group(2):
                case "<":
                    threshold = int(pattern.group(3))
                    for range_min, range_max, count in current_ranges:
                        if range_max < threshold:
                            new_ranges.append((operand - range_max, operand - range_min, count))
#                             print(new_ranges[-1:])
                        elif range_min < threshold:
                            new_ranges.append((operand - (threshold - 1), operand - range_min, count))
                            # print(f"{(range_min, threshold - 1)} => {new_ranges[-1]}")
                            new_ranges.append((threshold, range_max, count))
                            # print(new_ranges[-2:])
                        else:
                            new_ranges.append((range_min, range_max, count))
#                             print(new_ranges[-1:])
                case ">":
                    threshold = int(pattern.group(3))
                    for range_min, range_max, count in current_ranges:
                        if range_min > threshold:
                            new_ranges.append((operand - range_max, operand - range_min, count))
#                             print(new_ranges[-1:])
                        elif range_max > threshold:
                            new_ranges.append((range_min, threshold, count))
                            new_ranges.append((operand - range_max, operand - (threshold + 1), count))
#                             print(new_ranges[-2:])
                        else:
                            new_ranges.append((range_min, range_max, count))
#                             print(new_ranges[-1:])
                case _:
                    for range_min, range_max, count in current_ranges:
                        new_ranges.append((operand - range_max, operand - range_min, count))
#                         print(new_ranges[-1:])
#         print(current_ranges)
        current_ranges = normalise(new_ranges)
        # print(instruction)
        # print(current_ranges)
        # print()

    # print(current_ranges)
    # input()
    # print([count if range_min <= 2026 <= range_max else 0 for range_min, range_max, count in current_ranges])
    return sum(count if range_min <= target <= range_max else 0 for range_min, range_max, count in current_ranges)

# too high: 197397734430625
# too high: 215184791432126

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_lines()

    return "The number of location IDs that produce item number 2026 is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex0(self):
        print()
        addition_pattern: re.Pattern = re.compile(r"acc = acc \+ (-?\d+)(?: if acc ([<>]) (-?\d+))?")
        subtraction_pattern: re.Pattern = re.compile(r"acc = (-?\d+) - acc(?: if acc ([<>]) (-?\d+))?")

        def part1_execute(acc: int, instruction: str) -> int:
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
        def part1(puzzle_input):
            return sum(1 if reduce(part1_execute, puzzle_input, i) == 0 else 0 for i in range(-200, 201))

        for operand in range(-100, 101):
            print(f"Testing: acc = acc + {operand}")
            print(f"- Expecting: {part1([f"acc = acc + {operand}"])}")
            print(f"- Actual:    {solve([f"acc = acc + {operand}"], 0)}")
            self.assertEqual(part1([f"acc = acc + {operand}"]), solve([f"acc = acc + {operand}"], 0))

            for threshold in range(-10, 11):
                print(f"Testing: acc = acc + {operand} if acc < {threshold}")
                print(f"- Expecting: {part1([f"acc = acc + {operand} if acc < {threshold}"])}")
                print(f"- Actual:    {solve([f"acc = acc + {operand} if acc < {threshold}"], 0)}")
                self.assertEqual(part1([f"acc = acc + {operand} if acc < {threshold}"]), solve([f"acc = acc + {operand} if acc < {threshold}"], 0))
                print(f"Testing: acc = acc + {operand} if acc > {threshold}")
                print(f"- Expecting: {part1([f"acc = acc + {operand} if acc > {threshold}"])}")
                print(f"- Actual:    {solve([f"acc = acc + {operand} if acc > {threshold}"], 0)}")
                self.assertEqual(part1([f"acc = acc + {operand} if acc > {threshold}"]), solve([f"acc = acc + {operand} if acc > {threshold}"], 0))

            print(f"Testing: acc = {operand} - acc")
            print(f"- Expecting: {part1([f"acc = {operand} - acc"])}")
            print(f"- Actual:    {solve([f"acc = {operand} - acc"], 0)}")
            self.assertEqual(part1([f"acc = {operand} - acc"]), solve([f"acc = {operand} - acc"], 0))

            for threshold in range(-10, 11):
                print(f"Testing: acc = {operand} - acc if acc < {threshold}")
                print(f"- Expecting: {part1([f"acc = {operand} - acc if acc < {threshold}"])}")
                print(f"- Actual:    {solve([f"acc = {operand} - acc if acc < {threshold}"], 0)}")
                self.assertEqual(part1([f"acc = {operand} - acc if acc < {threshold}"]), solve([f"acc = {operand} - acc if acc < {threshold}"], 0))
                print(f"Testing: acc = {operand} - acc if acc > {threshold}")
                print(f"- Expecting: {part1([f"acc = {operand} - acc if acc > {threshold}"])}")
                print(f"- Actual:    {solve([f"acc = {operand} - acc if acc > {threshold}"], 0)}")
                self.assertEqual(part1([f"acc = {operand} - acc if acc > {threshold}"]), solve([f"acc = {operand} - acc if acc > {threshold}"], 0))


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
                                       "acc = acc + -359"][-1:]), 1)
    def test_ex2(self):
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
                                       "acc = acc + -359"][-2:]), 2)
    def test_ex3(self):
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
                                       "acc = acc + -359"][-3:]), 2)
    def test_ex4(self):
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
                                       "acc = acc + -359"][-4:]), 4)
    def test_ex5(self):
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
                                       "acc = acc + -359"][-5:]), 3)
    def test_ex6(self):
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
                                       "acc = acc + -359"][-6:]), 6)
    def test_ex7(self):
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
                                       "acc = acc + -359"][-7:]), 6)
    def test_ex8(self):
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
                                       "acc = acc + -359"][-8:]), 10)
    def test_ex9(self):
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
                                       "acc = acc + -359"][-9:]), 10)
    def test_ex10(self):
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
                                       "acc = acc + -359"][-10:]), 20)
    def test_ex11(self):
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
                                       "acc = acc + -359"][-11:]), 20)

    def test_ex100(self):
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
                                       "acc = acc + -359"]), 40)

if __name__ == "__main__":
    run(main)
