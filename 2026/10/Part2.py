#!/usr/bin/env python3

#Advent of Code
#2026 Day 10, Part 2
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from collections import defaultdict
from heapq import heappush, heappop
from math import inf, prod
import networkx as nx
from typing import Callable

def solve(puzzle_input: list[str]) -> int:
    def parse_region(description: list[str]) -> list[tuple[nx.Graph, tuple[int, int], tuple[int, int]]]:
        output: list[tuple[nx.Graph, tuple[int, int], tuple[int, int]]] = []
        subregion_width: int = int(len(description[1]) / description[1].count("@"))
        for left in range(0, len(description[1]) - 1, subregion_width):
            graph: nx.MultiDiGraph = nx.MultiDiGraph()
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
                        for dx, dy, instruction in [(0, -1, "U"), (0, 1, "D"), (-1, 0, "L"), (1, 0, "R")]:
                            if description[y + dy][x + dx] != "#":
                                graph.add_edge((x, y), (x + dx, y + dy), instruction=instruction)
                            else:
                                graph.add_edge((x, y), (x, y), instruction=instruction)
            output.append((graph, robot, shelter))
        return output

    def solve_region(description: list[str]) -> int:
        subregions = parse_region(description)

        distances_to_shelter: list[dict[tuple[int, int], int]] = [nx.single_target_shortest_path_length(graph, target=shelter) for graph, _, shelter in subregions]
        def distance_heuristic(nodes: tuple[tuple[int, int], ...]) -> float:
            return max(shortest_path_lengths[node] for node, shortest_path_lengths in zip(nodes, distances_to_shelter))

        # A* Search Algorithm, based on pseudocode from Wikipedia (https://en.wikipedia.org/wiki/A*_search_algorithm#Pseudocode)
        def reconstruct_path(came_from: dict[tuple[tuple[int, int], ...], tuple[tuple[int, int], ...]], current: tuple[tuple[int, int], ...]) -> list[tuple[tuple[int, int], ...]]:
            total_path: list[tuple[tuple[int, int], ...]] = [current]
            while current in came_from:
                current = came_from[current]
                total_path.append(current)
            return total_path

        def a_star(start: tuple[tuple[int, int], ...], goal: tuple[tuple[int, int], ...], h: Callable[[tuple[tuple[int, int], ...]], float]) -> list[tuple[tuple[int, int], ...]]:
            open_set: list[tuple[float, tuple[tuple[int, int], ...]]] = [(h(start), start)]

            came_from: dict[tuple[tuple[int, int], ...], tuple[tuple[int, int], ...]] = {}

            g_score: defaultdict[tuple[tuple[int, int], ...], float] = defaultdict(lambda: inf)
            g_score[start] = 0

            f_score: defaultdict[tuple[tuple[int, int], ...], float] = defaultdict(lambda: inf)
            f_score[start] = h(start)

            while open_set:
                _, current = heappop(open_set)
                if current == goal:
                    return reconstruct_path(came_from, current)

                for instruction in "UDLR":
                    new_locations = tuple([new_location for new_location in graph[location] if any(edge["instruction"] == instruction for edge in graph.get_edge_data(location, new_location).values())][0] for location, (graph, _, _) in zip(current, subregions))
                    if current != new_locations:
                        tentative_g_score = g_score[current] + 1 # (d(current, new_locations) = 1)
                        if tentative_g_score < g_score[new_locations]:
                            came_from[new_locations] = current
                            g_score[new_locations] = tentative_g_score
                            f_score[new_locations] = tentative_g_score + h(new_locations)
                            if new_locations not in open_set:
                                heappush(open_set, (f_score[new_locations], new_locations))
            raise RuntimeError("Unable to complete A* for region")

        return len(a_star(
            tuple(subregion[1] for subregion in subregions),
            tuple(subregion[2] for subregion in subregions),
            distance_heuristic
        )) - 1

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
                                       "###################"]), 21)

    def test_ex2(self):
        return self.assertEqual(solve(["#########################",
                                       "#@..#.#@....#@..#.#@....#",
                                       "#.###.#.#####.#.#.#####.#",
                                       "#.....#.#...#.#.#.#.#...#",
                                       "#####.#.#.###.###.#.#.###",
                                       "#....S#....S#....S#....S#",
                                       "#########################"]), 16)

    def test_ex3(self):
        return self.assertEqual(solve(["#########################",
                                       "#@..#...#@....#.#@......#",
                                       "#.#.#.#.#.#####.#.#.#####",
                                       "#.#...#.#.#.....#.#.....#",
                                       "#.#######.#.###.#.#####.#",
                                       "#...#...#.#...#.#.#...#.#",
                                       "#.#.#.###.###.#.#.###.#.#",
                                       "#.#....S#.....#S#...#..S#",
                                       "#########################"]), 34)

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
                                       "#########################"]), 11424)

if __name__ == "__main__":
    run(main)
