#!/usr/bin/env python3

#Advent of Code
#2026 Day 12, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

import networkx as nx

def solve(puzzle_input: list[str]) -> int:
    def parse_room(recursive: list[str], mundane: list[str]) -> tuple[list[str], dict[tuple[int, int], dict[tuple[int, int], int]]]:
        width: int = len(mundane[0])
        height: int = len(mundane)
        graph: nx.Graph = nx.Graph()
        for y, row in enumerate(mundane):
            for x, col in enumerate(row):
                if col == ".":
                    for dx, dy in [(0, 1), (1, 0)]:
                        if x + dx < width and y + dy < height and mundane[y + dy][x + dx] == ".":
                            graph.add_edge((x, y), (x + dx, y + dy))
        edges: list[tuple[int, int]] = [node for node in graph if node[0] == 0 or node[0] == width - 1 or node[1] == 0 or node[1] == height - 1]
        path_lengths: dict[tuple[int, int], dict[tuple[int, int], int]] = dict(nx.all_pairs_shortest_path_length(graph))
        output: dict[tuple[int, int], dict[tuple[int, int], int]] = {}
        for start in edges:
            output[start] = {}
            for target in edges:
                if start == target: continue
                if target in path_lengths[start]:
                    output[start][target] = path_lengths[start][target]
            if output[start] == {}:
                del output[start]
        return recursive, output

    room_schematics: dict[str, tuple[list[str], dict[tuple[int, int], dict[tuple[int, int], int]]]] = {}
    i: int = 0
    while i < len(puzzle_input):
        header: str = puzzle_input[i][6]
        i += 2

        recursive_lines: list[str] = []
        while puzzle_input[i] != "":
            recursive_lines.append(puzzle_input[i])
            i += 1
        i += 1

        mundane_lines: list[str] = []
        while i < len(puzzle_input) and puzzle_input[i] != "":
            mundane_lines.append(puzzle_input[i])
            i += 1
        i += 2

        room_schematics[header] = parse_room(recursive_lines, mundane_lines)
    print(room_schematics)

    return 0

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_lines()

    return "The fewest steps required to get from the leftmost column to the rightmost column is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["Room \"T\":",
                                       "",
                                       "92tt9",
                                       "2929t",
                                       "TTt2T",
                                       "ttt29",
                                       "99t9t",
                                       "",
                                       "##.##",
                                       "##..#",
                                       "..#..",
                                       "#...#",
                                       "##.##",
                                       "",
                                       "",
                                       "Room \"t\":",
                                       "",
                                       "t9tt9",
                                       "9t2tt",
                                       "t9t9t",
                                       "tt22t",
                                       "9tt29",
                                       "",
                                       "##.##",
                                       "##..#",
                                       "..#..",
                                       "#..##",
                                       "##.##",
                                       "",
                                       "",
                                       "Room \"9\":",
                                       "",
                                       "92229",
                                       "ttt9t",
                                       "t2ttt",
                                       "t9t29",
                                       "9tt9t",
                                       "",
                                       "##.##",
                                       "###.#",
                                       "..#..",
                                       "#.###",
                                       "##.##",
                                       "",
                                       "",
                                       "Room \"2\":",
                                       "",
                                       "92299",
                                       "222t2",
                                       "222t2",
                                       "9t222",
                                       "29229",
                                       "",
                                       "##.##",
                                       "#..##",
                                       "..#..",
                                       "##..#",
                                       "##.##"]), 19472200)

if __name__ == "__main__":
    run(main)
