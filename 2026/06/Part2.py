#!/usr/bin/env python3

#Advent of Code
#2026 Day 6, Part 2
#Solution by James C. (https://github.com/JamesMCo)

import os, sys
sys.path.append(os.path.abspath("../.."))
import unittest, util.read
from util.tests import run

from util.two_d_world import manhattan_distance
import networkx as nx

def solve(puzzle_input: list[str], fixed_coordinates: tuple[tuple[int, int], ...] = ((47,30), (29,59), (56,35)), target_light: str = "2026") -> str:
    graph: nx.Graph = nx.Graph()
    for light_description in puzzle_input:
        light = light_description.split("-")[0]
        for other in light_description.split("-")[1].split(","):
            graph.add_edge(light, other)

    # Overall strategy:
    # - Place the corners in coordinate-space
    # - Find the distances from the target light to the corners and fixed coordinates in graph-space
    # - Find the coordinates within the bounds of the corners in coordinate-space with those same distances

    def distances_in_graph_space(from_light: str, to_lights: tuple[str, ...]) -> list[int]:
        all_distances: dict[str, int] = nx.single_source_shortest_path_length(graph, source=from_light)
        return [all_distances[l] for l in to_lights]

    def distances_in_coordinate_space(from_light: tuple[int, int], to_lights: tuple[tuple[int, int], ...]) -> list[int]:
        return [manhattan_distance(*from_light, *l) for l in to_lights]

    # Place the corners in coordinate-space
    corner_names: tuple[str, ...] = tuple([l for l in graph if len(graph[l]) == 2])
    side_length: int = int(len(graph)**0.5) - 1 # (root(lights) is the number of lights on one edge, -1 gives offset from one corner to the other)
    corner_distances: list[list[int]] = sorted(sorted(distances_in_graph_space(c, ("1", "2", "3"))) for c in corner_names)
    corner_coordinates: tuple[tuple[int, int], ...] | None = None
    for y in range(0, min(f[1] for f in fixed_coordinates) + 1):
        for x in range(0, min(f[0] for f in fixed_coordinates) + 1):
            candidate_corners: list[tuple[int, int]] = [
                (x,               y),
                (x + side_length, y),
                (x,               y + side_length),
                (x + side_length, y + side_length)
            ]
            candidate_corner_distances: list[list[int]] = sorted(sorted(distances_in_coordinate_space(c, fixed_coordinates)) for c in candidate_corners)
            if candidate_corner_distances == corner_distances:
                corner_coordinates = tuple(candidate_corners)
                break
        if corner_coordinates is not None:
            break
    if corner_coordinates is None:
        raise RuntimeError(f"Unable to place corners in coordinate-space.")

    known_coordinates: dict[str, tuple[int, int]] = {
        "1": fixed_coordinates[0],
        "2": fixed_coordinates[1],
        "3": fixed_coordinates[2]
    }
    for name in corner_names:
        name_to_fixed: list[int] = distances_in_graph_space(name, ("1", "2", "3"))
        for coord in corner_coordinates:
            coord_to_fixed: list[int] = distances_in_coordinate_space(coord, fixed_coordinates)
            if name_to_fixed == coord_to_fixed:
                known_coordinates[name] = coord
                break

    # Find the distances from the target light to the corners and fixed coordinates in graph-space
    target_sequence_names: tuple[str, ...] = tuple(sorted(known_coordinates.keys()))
    target_sequence_coords: tuple[tuple[int, int], ...] = tuple(known_coordinates[name] for name in target_sequence_names)
    required_distance_sequence: list[int] = distances_in_graph_space(target_light, target_sequence_names)

    # Find the coordinates within the bounds of the corners in coordinate-space with those same distances
    for y in range(min(c[1] for c in corner_coordinates), max(c[1] for c in corner_coordinates) + 1):
        for x in range(min(c[0] for c in corner_coordinates), max(c[0] for c in corner_coordinates) + 1):
            if distances_in_coordinate_space((x, y), target_sequence_coords) == required_distance_sequence:
                return f"{x},{y}"

    raise RuntimeError(f"Unable to find coordinates of light \"{target_light}\".")

# wrong: 29,39
# wrong: 33,43

def main() -> tuple[str, str]:
    puzzle_input = util.read.as_lines()

    return "The coordinates of the light with ID 2026 are {}.", solve(puzzle_input)

class AOC_Tests(unittest.TestCase):
    def test_ex1(self):
        return self.assertEqual(solve(["7-8",
                                       "6-9,8",
                                       "1-4,6",
                                       "5-7,6,2",
                                       "9-2,4",
                                       "3-1",
                                       "8-3"], ((11,20), (10,22), (12,20)), "7"), "12,22")

if __name__ == "__main__":
    run(main)
