#!/usr/bin/env python3

#Advent of Code
#2026 Day 9, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

def solve(puzzle_input: list[str]) -> int:
    grid: dict[tuple[int, int], list[tuple[int, int]]] = {}

    def parse_grid():
        for y, row in enumerate(puzzle_input):
            for x, col in enumerate(row):
                match col:
                    case "#": # Obstruction
                        pass
                    case ".": # Damaged
                        grid[(x, y)] = []
                    case "|": # Vertical trace
                        grid[(x, y)] = [(x, y - 1), (x, y + 1)]
                    case "-": # Horizontal trace
                        grid[(x, y)] = [(x - 1, y), (x + 1, y)]
                    case "F": # Below/Right
                        grid[(x, y)] = [(x, y + 1), (x + 1, y)]
                    case "7": # Below/Left
                        grid[(x, y)] = [(x, y + 1), (x - 1, y)]
                    case "L": # Above/Right
                        grid[(x, y)] = [(x, y - 1), (x + 1, y)]
                    case "J": # Above/Left
                        grid[(x, y)] = [(x, y - 1), (x - 1, y)]

    def neighbours(x: int, y: int) -> list[tuple[int, int]]:
        return [
            (x + dx, y + dy)
            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]
            if (x + dx, y + dy) in grid
        ]

    def reconstruct_grid():
        changed: bool = True
        while changed:
            changed = False
            for coord in grid.keys():
                if len(grid[coord]) == 2:
                    continue

                all_neighbours: list[tuple[int, int]] = neighbours(*coord)
                not_impossible_connections: list[tuple[int, int]] = [
                    n for n in all_neighbours
                    if not (len(grid[n]) == 2 and coord not in grid[n])
                ]
                if len(not_impossible_connections) == 2:
                    grid[coord] = not_impossible_connections
                    changed = True
                    continue

                pointing_at_this: list[tuple[int, int]] = [
                    n for n in all_neighbours
                    if coord in grid[n]
                ]
                if len(pointing_at_this) == 2:
                    grid[coord] = pointing_at_this
                    changed = True
                    continue

    def position_factor(x: int, y: int) -> int:
        return 1 + (x * 1000) + y

    def print_time(coord: tuple[int, int]) -> int:
        x, y = coord
        connections: list[tuple[int, int]] = grid[(x, y)]
        if len(connections) == 0: # Damaged
            return 0
        elif connections[0][0] == connections[1][0]: # Vertical trace
            return 2 * position_factor(x, y)
        elif connections[0][1] == connections[1][1]: # Horizontal trace
            return 3 * position_factor(x, y)
        elif connections[0] == (x, y + 1) and connections[1] == (x + 1, y): # Below/Right
            return 5 * position_factor(x, y)
        elif connections[0] == (x, y + 1) and connections[1] == (x - 1, y): # Below/Left
            return 7 * position_factor(x, y)
        elif connections[0] == (x, y - 1) and connections[1] == (x + 1, y): # Above/Right
            return 11 * position_factor(x, y)
        elif connections[0] == (x, y - 1) and connections[1] == (x - 1, y): # Above/Left
            return 13 * position_factor(x, y)
        else:
            raise RuntimeError(f"Invalid trace connections at coordinates ({x}, {y}): {connections}")

    parse_grid()
    reconstruct_grid()
    return sum(map(print_time, grid.keys()))

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_lines()

    return "The number of microseconds it would take to print a partially-repaired mainboard is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["...#..",
                                       "......",
                                       "F...F.",
                                       "L..7..",
                                       "......",
                                       "...#.."]), 290521)

    def test_ex2(self):
        return self.assertEqual(solve(["F-7",
                                       "|#|",
                                       "L-J"]), 50104)

    def test_ex3(self):
        return self.assertEqual(solve(["..........",
                                       ".|.F..|...",
                                       "..|....-..",
                                       "...L.F-..J",
                                       "L...#...-.",
                                       ".....-...|",
                                       "..7#L..|..",
                                       "|.........",
                                       "..||..-.-.",
                                       ".........."]), 1853455)

if __name__ == "__main__":
    run(main)
