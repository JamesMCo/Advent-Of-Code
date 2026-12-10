#!/usr/bin/env python3

#Advent of Code
#2026 Day 10, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from math import prod
import networkx as nx

def solve(puzzle_input: list[str]) -> int:
    def parse_region(description: list[str]) -> list[tuple[nx.Graph, tuple[int, int], tuple[int, int]]]:
        output: list[tuple[nx.Graph, tuple[int, int], tuple[int, int]]] = []
        subregion_width: int = int(len(description[1]) / description[1].count("@"))
        for left in range(0, len(description[1]) - 1, subregion_width):
            graph: nx.Graph = nx.Graph()
            robot: tuple[int, int] = (-1, -1)
            shelter: tuple[int, int] = (-1, -1)
            right = left + subregion_width + 1 # Include right-side boundary wall
            for y, row in enumerate(description):
                for x, col in enumerate(row[left:right], start=left):
                    if col == "@":
                        robot = (x, y)
                    elif col == "S":
                        shelter = (x, y)

                    if col != "#":
                        for dx, dy in [(0, 1), (1, 0)]:
                            if description[y + dy][x + dx] != "#":
                                graph.add_edge((x, y), (x + dx, y + dy))
            output.append((graph, robot, shelter))
        return output

    def solve_region(description: list[str]) -> int:
        return sum(int(nx.shortest_path_length(graph, source=robot, target=shelter)) for graph, robot, shelter in parse_region(description))

    region_descriptions: list[list[str]] = [[]]
    for line in puzzle_input:
        if line == "":
            region_descriptions.append([])
        else:
            region_descriptions[-1].append(line)

    return prod(map(solve_region, region_descriptions))

def main() -> tuple[str, int]:
    puzzle_input = util.read.as_lines()

    return "The product of the minimum number of instructions required for each region is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["###################",
                                       "#@#...#@....#@....#",
                                       "#.#.#.#.###.#.#####",
                                       "#...#.#.#.#.#.#...#",
                                       "#.#####.#.#.#.#.#.#",
                                       "#....S#...#S#...#S#",
                                       "###################"]), 28)

    def test_ex2(self):
        return self.assertEqual(solve(["#########################",
                                       "#@..#.#@....#@..#.#@....#",
                                       "#.###.#.#####.#.#.#####.#",
                                       "#.....#.#...#.#.#.#.#...#",
                                       "#####.#.#.###.###.#.#.###",
                                       "#....S#....S#....S#....S#",
                                       "#########################"]), 36)

    def test_ex3(self):
        return self.assertEqual(solve(["#########################",
                                       "#@..#...#@....#.#@......#",
                                       "#.#.#.#.#.#####.#.#.#####",
                                       "#.#...#.#.#.....#.#.....#",
                                       "#.#######.#.###.#.#####.#",
                                       "#...#...#.#...#.#.#...#.#",
                                       "#.#.#.###.###.#.#.###.#.#",
                                       "#.#....S#.....#S#...#..S#",
                                       "#########################"]), 48)

    def test_ex4(self):
        return self.assertEqual(solve(["###################",
                                       "#@#...#@....#@....#",
                                       "#.#.#.#.###.#.#####",
                                       "#...#.#.#.#.#.#...#",
                                       "#.#####.#.#.#.#.#.#",
                                       "#....S#...#S#...#S#",
                                       "###################",
                                       "",
                                       "#########################",
                                       "#@..#.#@....#@..#.#@....#",
                                       "#.###.#.#####.#.#.#####.#",
                                       "#.....#.#...#.#.#.#.#...#",
                                       "#####.#.#.###.###.#.#.###",
                                       "#....S#....S#....S#....S#",
                                       "#########################",
                                       "",
                                       "#########################",
                                       "#@..#...#@....#.#@......#",
                                       "#.#.#.#.#.#####.#.#.#####",
                                       "#.#...#.#.#.....#.#.....#",
                                       "#.#######.#.###.#.#####.#",
                                       "#...#...#.#...#.#.#...#.#",
                                       "#.#.#.###.###.#.#.###.#.#",
                                       "#.#....S#.....#S#...#..S#",
                                       "#########################"]), 48384)

if __name__ == "__main__":
    run(main)
