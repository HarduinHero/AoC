# Autor Harduin_Hero
# Advent of Code 2026 (https://adventofcode.com/)
# Puzzle 02

from main_part1 import get_filecontent
from main_part1 import WAYPOINTS, LOOKUP_TABLE

def get_dists(origin, available_dest) -> list[tuple[str, int]] :
    output = []
    for dest in available_dest :
        output.append((dest, LOOKUP_TABLE[(origin, dest)]))
    return output

def main_p2(target:str) -> int:
    input_data = get_filecontent(target)[0]

    letter_counts = {l : input_data.count(l) for l in WAYPOINTS if input_data.count(l) > 0}
    current_waypoint = 'r'
    result = 0

    while len(letter_counts) > 0 :
        best_instruction, dist = max(get_dists(current_waypoint, letter_counts.keys()), key = lambda t: t[1])
        result += dist * letter_counts[best_instruction]
        current_waypoint = best_instruction
        del letter_counts[best_instruction]
        if len(letter_counts) > 0 :
            best_instruction, dist = max(get_dists(current_waypoint, letter_counts.keys()), key = lambda t: t[1])
            result += dist
            letter_counts[best_instruction] -= 1
            current_waypoint = best_instruction

    return result

if __name__ == "__main__" :

    #target = "src/input_ex.txt"
    target = "src/input.txt"

    out = main_p2(target)
    print(out)
