# Autor Harduin_Hero
# Advent of Code 2026 (https://adventofcode.com/)
# Puzzle 03

from main_part1 import get_filecontent
from itertools import combinations
from math import factorial
import multiprocessing

VERY_VERBOSE = False
VERBOSE = True

def print_square(xw:int, yw:int, square_points:set[tuple[int,int]]) :
    for y in range(yw) :
        line = ''
        for x in range(xw) :
            line += '#' if (x, y) in square_points else '.'
        print(line)


def main_p2(target:str) -> int:
    input_data = get_filecontent(target)

    square_count = 0

    # Transform to real_space
    points = [] # (x, y)
    for y in range(len(input_data)) :
        for x in range(len(input_data[y])) :
            if input_data[y][x] == '#' :
                points.append((x, y))

    if VERBOSE :
        print(f'- {len(points)} points found.')

    # Define all segments, measure them and group them by length
    segments : dict[tuple[tuple[int, int],tuple[int, int]],int] = {}
    segments_per_length : dict[int,list[tuple[tuple[int, int],tuple[int, int]]]] = {}
    for i in range(len(points)) :
        p1 = points[i]
        for j in range(i, len(points)) :
            if i == j :
                continue
            p2 = points[j]
            D2_p1p2 = pow(p2[0] - p1[0], 2) + pow(p2[1] - p1[1], 2)
            segments[(p1, p2)] = D2_p1p2
            segments_per_length[D2_p1p2] = [*segments_per_length.get(D2_p1p2, []), (p1,p2)]

    if VERBOSE :
        print(f'- For {len(segments)} segments.')
        print(f'- With {len(segments_per_length)} length groups.')
    length_group_index = 1
    for length, segments_of_length in segments_per_length.items() :
        if len(segments_of_length) < 4 :
            # eliminate length group that dont have at least 4 points
            if VERBOSE :
                print(f'- Dismiss group {length_group_index}/{len(segments_per_length)}.')
            length_group_index += 1
            continue
        else :
            if VERBOSE :
                print(f'- Working on group {length_group_index}/{len(segments_per_length)} : {factorial(len(segments_of_length)) / (factorial(4) * factorial(len(segments_of_length) - 4))} candidates.')
            length_group_index += 1
            for possible_square in combinations(segments_of_length, 4) :
                possible_square_points: list[tuple[int, int]] = []
                for seg in possible_square :
                    possible_square_points.extend(seg)
                unique_possible_square_points = set(possible_square_points)
                if len(unique_possible_square_points) != 4 :
                    # eliminate if the candidate dont use exactly 4 points
                    continue

                possible_square_points_counts = [possible_square_points.count(p) != 2 for p in unique_possible_square_points]
                if any(possible_square_points_counts) :
                    # eliminate candidate if each point do not apear exactly 2 times
                    continue

                diag1_p1 = possible_square[0][0]
                diag2_p1 = possible_square[0][1]
                diag1_p2 = None
                diag2_p2 = None
                for i in range(1, len(possible_square)) :
                    current_seg = list(possible_square[i])
                    if diag1_p1 in current_seg :
                        current_seg.remove(diag1_p1)
                        diag2_p2 = current_seg[0]
                    if diag2_p1 in current_seg :
                        current_seg.remove(diag2_p1)
                        diag1_p2 = current_seg[0]

                if diag1_p2 is None or diag2_p2 is None :
                    raise ValueError("something went teribly wrong when trying to find diagonals.")

                diag1_length = segments.get((diag1_p1, diag1_p2))
                diag2_length = segments.get((diag2_p1, diag2_p2))

                if diag1_length != diag2_length :
                    # eliminates candidate if diagonals arent same length
                    continue

                if VERY_VERBOSE :
                    print(possible_square, length)
                    print(f"diag1 = ({diag1_p1}, {diag1_p2}) = {diag1_length} | diag2 = {diag2_length}")
                    print_square(len(input_data[0]), len(input_data), set(possible_square_points))
                square_count += 1

    return square_count

if __name__ == "__main__" :

    target = "src/examples/input_ex_30_1.txt"
    target = "src/input.txt"

    out = main_p2(target)
    print(out)
