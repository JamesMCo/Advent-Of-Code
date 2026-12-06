#!/usr/bin/env python3

#Advent of Code
#2026 Day 6, Part 1
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

import networkx as nx

def solve(puzzle_input: list[str]) -> str:
    graph: nx.Graph = nx.Graph()
    for light_description in puzzle_input:
        light = light_description.split("-")[0]
        for other in light_description.split("-")[1].split(","):
            graph.add_edge(light, other)

    # Overall strategy:
    # - Find the lights with 2 connections (the corners)
    # - Find the shortest paths from all lights with 4 connections to all corners
    # - The middle of the grid has equal distance to all corners

    corners: list[str] = [l for l in graph if len(graph[l]) == 2]
    for light in [l for l in graph if len(graph[l]) == 4]:
        distances: dict[str, int] = nx.single_source_shortest_path_length(graph, source=light)
        if len({distances[corner] for corner in corners}) == 1:
            return light
    raise RuntimeError("Unable to find middle of grid.")

def main() -> tuple[str, str]:
    puzzle_input = util.read.as_lines()

    return "The ID of the light in the middle of the grid is {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["7-8",
                                       "6-9,8",
                                       "1-4,6",
                                       "5-7,6,2",
                                       "9-2,4",
                                       "3-1",
                                       "8-3"]), "6")

if __name__ == "__main__":
    run(main)
