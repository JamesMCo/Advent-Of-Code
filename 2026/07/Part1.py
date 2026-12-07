#!/usr/bin/env python3

#Advent of Code
#2026 Day 7, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from enum import auto, StrEnum
from typing import Self

def solve(puzzle_input: list[str]) -> str:
    instructions: dict[str, "Instruction"] = {}

    class InstructionType(StrEnum):
        GIVEN   = auto()
        OFFSET  = auto()
        BETWEEN = auto()

    class Instruction:
        name: str
        x: int | None
        y: int | None
        instruction_type: InstructionType

        offset_x: int | None
        offset_y: int | None
        offset_target: str | None

        between_target_a: str | None
        between_target_b: str | None

        def __init__(self: Self, description: str) -> None:
            parts: list[str] = description.split()

            self.name = parts[0]
            instructions[self.name] = self

            if parts[2] == "at":
                self.instruction_type = InstructionType.GIVEN
                self.x, self.y = int(parts[3].split(",")[0]), int(parts[3].split(",")[1])

                self.offset_x, self.offset_y, self.offset_target = None, None, None
                self.between_target_a, self.between_target_b = None, None
            elif parts[3] == "from":
                self.instruction_type = InstructionType.OFFSET
                self.offset_x, self.offset_y = int(parts[2].split(",")[0]), int(parts[2].split(",")[1])
                self.offset_target = parts[4]

                self.x, self.y = None, None
                self.between_target_a, self.between_target_b = None, None
            elif parts[2] == "between":
                self.instruction_type = InstructionType.BETWEEN
                self.between_target_a, self.between_target_b = parts[3], parts[5]

                self.x, self.y = None, None
                self.offset_x, self.offset_y, self.offset_target = None, None, None

        def __str__(self: Self) -> str:
            if self.x is not None and self.y is not None:
                return f"{self.name} is at {self.x},{self.y}"
            else:
                match self.instruction_type:
                    case InstructionType.GIVEN:
                        return f"{self.name} is at {self.x},{self.y}"
                    case InstructionType.OFFSET:
                        return f"{self.name} is {"+" if self.offset_x >= 0 else ""}{self.offset_x},{"+" if self.offset_y >= 0 else ""}{self.offset_y} from {self.offset_target}"
                    case InstructionType.BETWEEN:
                        return f"{self.name} is between {self.between_target_a} and {self.between_target_b}"

        def get_coordinates(self: Self) -> tuple[int, int]:
            if self.x is None or self.y is None:
                if self.instruction_type == InstructionType.OFFSET:
                    base_coordinates: tuple[int, int] = instructions[self.offset_target].get_coordinates()
                    self.x = base_coordinates[0] + self.offset_x
                    self.y = base_coordinates[1] + self.offset_y
                elif self.instruction_type == InstructionType.BETWEEN:
                    coordinates_a: tuple[int, int] = instructions[self.between_target_a].get_coordinates()
                    coordinates_b: tuple[int, int] = instructions[self.between_target_b].get_coordinates()
                    self.x = int((coordinates_a[0] + coordinates_b[0]) / 2)
                    self.y = int((coordinates_a[1] + coordinates_b[1]) / 2)

            return self.x, self.y

        def get_coordinates_str(self: Self) -> str:
            # Get the coordinates (automatically stored in self.x, self.y)
            self.get_coordinates()
            # Format for the puzzle answer
            return f"{self.x},{self.y}"

    for instruction in puzzle_input:
        Instruction(instruction)
    return instructions["SHOVEL"].get_coordinates_str()

def main() -> tuple[str, str]:
    puzzle_input = util.read.as_lines()

    return "The coordinates of the SHOVEL are {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["A is at 10606,13707",
                                       "B is +17,-161 from A",
                                       "C is -91,+60 from D",
                                       "E is at 10379,13888",
                                       "G is +0,-0 from H",
                                       "SHOVEL is between F and C",
                                       "F is at 9960,13817",
                                       "D is between E and B"]), "10185,13797")

if __name__ == "__main__":
    run(main)
