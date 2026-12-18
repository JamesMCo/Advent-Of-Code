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
    room_width: int = len(puzzle_input[2])
    room_height: int = puzzle_input[2:].index("")

    def parse_room(recursive: list[str], mundane: list[str]) -> tuple[list[str], dict[tuple[tuple[int, int], tuple[int, int]], int]]:
        graph: nx.Graph = nx.Graph()
        for y, row in enumerate(mundane):
            for x, col in enumerate(row):
                if col == ".":
                    for dx, dy in [(0, 1), (1, 0)]:
                        if x + dx < room_width and y + dy < room_height and mundane[y + dy][x + dx] == ".":
                            graph.add_edge((x, y), (x + dx, y + dy))
        edges: list[tuple[int, int]] = [node for node in graph if node[0] == 0 or node[0] == room_width - 1 or node[1] == 0 or node[1] == room_height - 1]
        path_lengths: dict[tuple[int, int], dict[tuple[int, int], int]] = dict(nx.all_pairs_shortest_path_length(graph))
        output: dict[tuple[tuple[int, int], tuple[int, int]], int] = {}
        for start in edges:
            for target in edges:
                if start == target: continue
                if target in path_lengths[start]:
                    output[(start, target)] = path_lengths[start][target]
        return recursive, output

    room_schematics: dict[str, tuple[list[str], dict[tuple[tuple[int, int], tuple[int, int]], int]]] = {}
    def build_room_schematics():
        i: int = 0
        while i < len(puzzle_input):
            name: str = puzzle_input[i][6]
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

            room_schematics[name] = parse_room(recursive_lines, mundane_lines)
    build_room_schematics()

    horizontal_connections_cache: dict[tuple[str, str], list[tuple[int, int]]] = {}
    vertical_connections_cache: dict[tuple[str, str], list[tuple[int, int]]] = {}

    def build_room_schematics_at_depth(room_name: str, depth: int) -> dict[tuple[tuple[int, int], tuple[int, int]], int]:
        schematic = room_schematics[room_name][0]
        graph: nx.Graph = nx.Graph()
        cells: list[list[dict[tuple[tuple[int, int], tuple[int, int]], int]]] = [[room_schematics[col][1] for col in row] for row in schematic]
        for y, row in enumerate(cells):
            for x, col in enumerate(row):
                # Filter out cells without a path through them
                if col != {}:
                    # Internal connections
                    for (from_node, to_node), weight in col.items():
                        graph.add_edge((x, y, from_node), (x, y, to_node), weight=weight)
                    # Find connections to neighbouring cells
                    if x + 1 < len(row):
                        if schematic[y][x + 1] != {}:
                            if (schematic[y][x], schematic[y][x + 1]) not in horizontal_connections_cache:
                                cache_output: list[tuple[int, int]] = []
                                our_right_edge: set[tuple[int, int]] = set()
                                for from_node, _ in col:
                                    if from_node[0] == room_width - 1:
                                        our_right_edge.add(from_node)
                                for their_from_node, _ in row[x + 1]:
                                    if their_from_node[0] == 0:
                                        for candidate_ours in our_right_edge:
                                            if candidate_ours[1] == their_from_node[1]:
                                                cache_output.append(candidate_ours)
                                horizontal_connections_cache[(schematic[y][x], schematic[y][x + 1])] = cache_output
                            for horizontal_connection in horizontal_connections_cache[(schematic[y][x], schematic[y][x + 1])]:
                                graph.add_edge((x, y, horizontal_connection), (x + 1, y, (0, horizontal_connection[1])), weight=1)
                    if y + 1 < len(cells):
                        if schematic[y + 1][x] != {}:
                            if (schematic[y][x], schematic[y + 1][x]) not in vertical_connections_cache:
                                cache_output: list[tuple[int, int]] = []
                                our_bottom_edge: set[tuple[int, int]] = set()
                                for from_node, _ in col:
                                    if from_node[1] == room_height - 1:
                                        our_bottom_edge.add(from_node)
                                for their_from_node, _ in cells[y + 1][x]:
                                    if their_from_node[1] == 0:
                                        for candidate_ours in our_bottom_edge:
                                            if candidate_ours[0] == their_from_node[0]:
                                                cache_output.append(candidate_ours)
                                vertical_connections_cache[(schematic[y][x], schematic[y + 1][x])] = cache_output
                            for vertical_connection in vertical_connections_cache[(schematic[y][x], schematic[y + 1][x])]:
                                graph.add_edge((x, y, vertical_connection), (x, y, (vertical_connection[0], 0)), weight=1)

        def local_to_global(cell_coordinates: tuple[int, int, tuple[int, int]]) -> tuple[int, int]:
            return (cell_coordinates[0] * (room_width ** depth)) + cell_coordinates[2][0], (cell_coordinates[1] * (room_height ** depth)) + cell_coordinates[2][1]

        # Insight from the subreddit suggests that inputs might have been created such that
        # only the centres of rooms at each depth are be necessary
        middle_edge_cells: list[tuple[int, int]] = [(0, room_height // 2), (room_width - 1, room_height // 2), (room_width // 2, 0), (room_width // 2, room_height - 1)]
        edges: list[tuple[int, int, tuple[int, int]]] = []
        for cell in graph:
            cell_x, cell_y, (cell_innerx, cell_innery) = cell

            if (cell_x, cell_y) in middle_edge_cells:
                # Left edge
                if cell_x == 0 and cell_innerx == 0 and cell_innery == room_height // 2:
                    edges.append(cell)
                # Right edge
                elif cell_x == room_width - 1 and cell_innerx == room_width - 1 and cell_innery == room_height // 2:
                    edges.append(cell)

                # Top edge
                if cell_y == 0 and cell_innerx == room_width // 2 and cell_innery == 0:
                    edges.append(cell)
                # Bottom edge
                elif cell_y == room_height - 1 and cell_innerx == room_width // 2 and cell_innery == room_height - 1:
                    edges.append(cell)

        path_lengths: dict[tuple[int, int, tuple[int, int]], dict[tuple[int, int, tuple[int, int]], int]] = {}
        for source in edges:
            if source not in path_lengths:
                path_lengths[source] = {}
            for target in edges:
                if source == target: continue
                if target in path_lengths[source]: continue

                if target not in path_lengths:
                    path_lengths[target] = {}
                try:
                    path_lengths[source][target] = path_lengths[target][source] = nx.shortest_path_length(graph, source=source, target=target, weight="weight")
                except nx.NetworkXNoPath:
                    continue
        output: dict[tuple[tuple[int, int], tuple[int, int]], int] = {}

        for start in edges:
            local_to_global_start: tuple[int, int] = local_to_global(start)
            for target in edges:
                if start == target: continue
                if target in path_lengths[start]:
                    local_to_global_target = local_to_global(target)
                    output[(local_to_global_start, local_to_global_target)] = path_lengths[start][target]
                    output[(local_to_global_target, local_to_global_start)] = path_lengths[start][target]
        return output


    total_depth: int = 2
    for iteration in range(1, total_depth + 1):
        new_schematics: dict[str, tuple[list[str], dict[tuple[tuple[int, int], tuple[int, int]], int]]] = {}
        horizontal_connections_cache = {}
        vertical_connections_cache = {}

        for room, (original_mundane, _) in room_schematics.items():
            new_schematics[room] = (original_mundane, build_room_schematics_at_depth(room, iteration))

        room_schematics = new_schematics

    overall_room: dict[tuple[tuple[int, int], tuple[int, int]], int] = room_schematics["T"][1]
    right_edge: int = (room_width ** (total_depth + 1)) - 1
    shortest_known_distance: int = -1
    for from_node, to_node in overall_room:
        if from_node[0] == 0:
            if to_node[0] == right_edge:
                if shortest_known_distance == -1:
                    shortest_known_distance = overall_room[(from_node, to_node)]
                else:
                    shortest_known_distance = min(shortest_known_distance, overall_room[(from_node, to_node)])

    return shortest_known_distance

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
