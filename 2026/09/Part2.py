#!/usr/bin/env python3

#Advent of Code
#2026 Day 9, Part 2
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from collections import defaultdict, deque
from enum import auto, StrEnum
import networkx as nx

# Solution based in part on insights from this comment by /u/olamberti on the subreddit
# https://www.reddit.com/r/adventofcode/comments/1yghwul/comment/19tv9a4ejaow4/

def solve(puzzle_input: list[str]) -> int:
    neighbours: nx.Graph = nx.Graph()
    traces: nx.Graph = nx.Graph()

    def parse_grid():
        width: int = len(puzzle_input[0])
        height: int = len(puzzle_input)

        for y, row in enumerate(puzzle_input):
            for x, col in enumerate(row):
                if col == "#":
                    continue
                for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    if 0 <= x + dx < width and 0 <= y + dy < height and puzzle_input[y + dy][x + dx] != "#":
                        neighbours.add_edge((x, y), (x + dx, y + dy))

                match col:
                    case "#": # Obstruction
                        pass
                    case ".": # Damaged
                        traces.add_node((x, y))
                    case "|": # Vertical trace
                        traces.add_edge((x, y), (x, y - 1))
                        traces.add_edge((x, y), (x, y + 1))
                    case "-": # Horizontal trace
                        traces.add_edge((x, y), (x - 1, y))
                        traces.add_edge((x, y), (x + 1, y))
                    case "F": # Below/Right
                        traces.add_edge((x, y), (x, y + 1))
                        traces.add_edge((x, y), (x + 1, y))
                    case "7": # Below/Left
                        traces.add_edge((x, y), (x, y + 1))
                        traces.add_edge((x, y), (x - 1, y))
                    case "L": # Above/Right
                        traces.add_edge((x, y), (x, y - 1))
                        traces.add_edge((x, y), (x + 1, y))
                    case "J": # Above/Left
                        traces.add_edge((x, y), (x, y - 1))
                        traces.add_edge((x, y), (x - 1, y))

    class TraceState(StrEnum):
        VALID = auto()
        MAYBE = auto()
        IMPOSSIBLE = auto()

    def are_traces_valid(current_grid: nx.Graph, source: tuple[int, int] | None = None) -> TraceState:
        try:
            candidate_cycle = nx.find_cycle(current_grid, source)
            if len(candidate_cycle) == len(current_grid):
                return TraceState.VALID
            else:
                return TraceState.IMPOSSIBLE
        except nx.NetworkXNoCycle:
            return TraceState.MAYBE

    def position_factor(x: int, y: int) -> int:
        return 1 + (x * 1000) + y

    def print_time(current_grid: nx.Graph, coord: tuple[int, int]) -> int:
        x, y = coord
        connections: list[tuple[int, int]] = list(current_grid[(x, y)])
        if len(connections) != 2: # Damaged
            return 0
        elif connections[0][0] == connections[1][0]: # Vertical trace
            return 2 * position_factor(x, y)
        elif connections[0][1] == connections[1][1]: # Horizontal trace
            return 3 * position_factor(x, y)
        elif (x, y + 1) in connections and (x + 1, y) in connections: # Below/Right
            return 5 * position_factor(x, y)
        elif (x, y + 1) in connections and (x - 1, y) in connections: # Below/Left
            return 7 * position_factor(x, y)
        elif (x, y - 1) in connections and (x + 1, y) in connections: # Above/Right
            return 11 * position_factor(x, y)
        elif (x, y - 1) in connections and (x - 1, y) in connections: # Above/Left
            return 13 * position_factor(x, y)
        else:
            raise RuntimeError(f"Invalid trace connections at coordinates ({x}, {y}): {connections}")

    def full_print_time(current_grid: nx.Graph) -> int:
        return sum([print_time(current_grid, coord) for coord in current_grid])

    def part1(current_grid: nx.Graph) -> nx.Graph:
        changed: bool = True
        while changed:
            changed = False
            for coord in current_grid:
                if len(current_grid[coord]) == 2:
                    continue

                all_neighbours: list[tuple[int, int]] = list(neighbours.neighbors(coord))
                not_impossible_connections: list[tuple[int, int]] = [
                    n for n in all_neighbours
                    if (n in current_grid[coord]) or (len(current_grid[n]) != 2)
                ]
                if len(not_impossible_connections) == 2:
                    for connection in not_impossible_connections:
                        current_grid.add_edge(coord, connection)
                    changed = True
                    continue

                pointing_at_this: list[tuple[int, int]] = [
                    n for n in all_neighbours
                    if coord in current_grid[n]
                ]
                if len(pointing_at_this) == 2:
                    for connection in pointing_at_this:
                        current_grid.add_edge(coord, connection)
                    changed = True
                    continue
        return current_grid

    def part1_avoiding_disallowed(current_grid: nx.Graph, disallowed_connections: defaultdict[tuple[int, int], set[tuple[int, int]]]) -> nx.Graph:
        changed: bool = True
        while changed:
            changed = False
            for coord in current_grid:
                if len(current_grid[coord]) == 2:
                    continue

                all_neighbours: list[tuple[int, int]] = list(neighbours.neighbors(coord))
                not_impossible_connections: list[tuple[int, int]] = [
                    n for n in all_neighbours
                    if (n in current_grid[coord]) or (len(current_grid[n]) != 2 and n not in disallowed_connections[coord])
                ]
                if len(not_impossible_connections) == 2:
                    for connection in not_impossible_connections:
                        current_grid.add_edge(coord, connection)
                    changed = True
                    continue

                pointing_at_this: list[tuple[int, int]] = [
                    n for n in all_neighbours
                    if coord in current_grid[n]
                ]
                if len(pointing_at_this) == 2:
                    for connection in pointing_at_this:
                        current_grid.add_edge(coord, connection)
                    changed = True
                    continue
        return current_grid

    def reconstruct_grid(original_grid: nx.Graph) -> nx.Graph:
        current_grid = original_grid.copy()
        disallowed_connections: defaultdict[tuple[int, int], set[tuple[int, int]]] = defaultdict(set)

        while are_traces_valid(current_grid) != TraceState.VALID:
            # Run part 1 on the grid
            current_grid = part1(current_grid.copy())

            # Find disallowed connections (cause an invalid cycle)
            for coord in current_grid:
                if len(current_grid[coord]) == 1:
                    known_connection = list(current_grid[coord].keys())[0]
                    for neighbour in neighbours[coord]:
                        if neighbour != known_connection and len(current_grid[neighbour]) != 2:
                            current_grid.add_edge(coord, neighbour)
                            if are_traces_valid(current_grid, coord) == TraceState.IMPOSSIBLE:
                                disallowed_connections[coord].add(neighbour)
                                disallowed_connections[neighbour].add(coord)
                            current_grid.remove_edge(coord, neighbour)

            # Run a modified version of part 1, taking into account disallowed connections
            current_grid = part1_avoiding_disallowed(current_grid.copy(), disallowed_connections)

            # Repeat until all traces are connected in one cycle

        return current_grid

    parse_grid()
    traces = reconstruct_grid(traces)
    return full_print_time(traces)

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_lines()

    return "The number of microseconds it would take to print a fully-repaired mainboard is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["...#..",
                                       "......",
                                       "F...F.",
                                       "L..7..",
                                       "......",
                                       "...#.."]), 662985)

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
                                       ".........."]), 2663193)

if __name__ == "__main__":
    run(main)
