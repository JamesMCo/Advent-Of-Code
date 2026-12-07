#!/usr/bin/env python3

#Advent of Code
#2026 Day 7, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

import z3

def solve(puzzle_input: list[str]) -> str:
    locations = {}
    for instruction in puzzle_input:
        parts = instruction.split()
        if parts[0] not in locations:
            locations[parts[0]] = (z3.Real(f"{parts[0]}_x"), z3.Real(f"{parts[0]}_y"))
        if parts[3] == "from":
            if parts[4] not in locations:
                locations[parts[4]] = (z3.Real(f"{parts[4]}_x"), z3.Real(f"{parts[4]}_y"))
        elif parts[2] == "between":
            if parts[3] not in locations:
                locations[parts[3]] = (z3.Real(f"{parts[3]}_x"), z3.Real(f"{parts[3]}_y"))
            if parts[5] not in locations:
                locations[parts[5]] = (z3.Real(f"{parts[5]}_x"), z3.Real(f"{parts[5]}_y"))
    solver = z3.Solver()

    for instruction in puzzle_input:
        parts = instruction.split()
        loc_x, loc_y = locations[parts[0]]
        if parts[2] == "at":
            # Given
            x = int(parts[3].split(",")[0])
            y = int(parts[3].split(",")[1])
            solver.add(loc_x == x)
            solver.add(loc_y == y)
        elif parts[3] == "from":
            # Offset
            offset_x = int(parts[2].split(",")[0])
            offset_y = int(parts[2].split(",")[1])
            target_loc_x, target_loc_y = locations[parts[4]]

            solver.add(loc_x == target_loc_x + offset_x)
            solver.add(loc_y == target_loc_y + offset_y)
        elif parts[2] == "between":
            # Between
            target_a_loc_x, target_a_loc_y = locations[parts[3]]
            target_b_loc_x, target_b_loc_y = locations[parts[5]]

            solver.add(loc_x == (target_a_loc_x + target_b_loc_x) / 2)
            solver.add(loc_y == (target_a_loc_y + target_b_loc_y) / 2)

    solver.solve_for(locations["X"])
    if solver.check() == z3.unsat:
        raise RuntimeError("Unable to solve for coordinates of the X")
    model = solver.model()
    return f"{model[locations["X"][0]].as_long()},{model[locations["X"][1]].as_long()}"

def main() -> tuple[str, str]:
    puzzle_input = util.read.as_lines()

    return "The coordinates of the X are {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    @unittest.skip("No test cases")
    def test_ex1(self):
        pass

if __name__ == "__main__":
    run(main)
