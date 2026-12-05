#!/usr/bin/env python3

#Advent of Code
#2026 Day 5, Part 2
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

import re
from typing import Callable

def solve(puzzle_input: str) -> int:
    append_pattern: re.Pattern   = re.compile(r"\[(\d+)]")
    multiply_pattern: re.Pattern = re.compile(r"\[\*(\d+)]")
    divide_pattern: re.Pattern   = re.compile(r"\[/(\d+)]")
    replace_pattern: re.Pattern  = re.compile(r"\[(\d+)->(\d+)]")
    oct_pattern: re.Pattern      = re.compile(r"\[oct]")
    bksp_pattern: re.Pattern     = re.compile(r"\[bksp]")

    def parse_button(description: str) -> Callable[[int], int]:
        if match := append_pattern.fullmatch(description):
            return lambda display: display * (10 ** len(match.group(1))) + int(match.group(1))
        elif match := multiply_pattern.fullmatch(description):
            return lambda display: display * int(match.group(1))
        elif match := divide_pattern.fullmatch(description):
            return lambda display: display // int(match.group(1))
        elif match := replace_pattern.fullmatch(description):
            return lambda display: int(str(display).replace(match.group(1), match.group(2)))
        elif oct_pattern.fullmatch(description):
            return lambda display: int(oct(display)[2:])
        elif bksp_pattern.fullmatch(description):
            return lambda display: int("0" + str(display)[:-1])
        raise ValueError(f"Unable to parse button description: \"{description}\"")

    parsed_buttons: list[Callable[[int], int]] = list(map(parse_button, puzzle_input.split()))

    queue: set[int] = {0}
    seen_displays: set[int] = set()

    while queue:
        display = queue.pop()
        seen_displays.add(display)
        for button in parsed_buttons:
            new_display: int = button(display)
            if new_display >= 10000 or new_display in seen_displays:
                continue
            queue.add(new_display)

    return sum(seen_displays)

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_string()

    return "The sum of every number reachable in any number of button presses is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve("[9] [*9] [/2] [1->9] [oct] [bksp]"), 35332647)

if __name__ == "__main__":
    run(main)
