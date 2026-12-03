# Autor Harduin_Hero
# Advent of Code 2025 (https://adventofcode.com/)
# Puzzle 05

from main_part1 import get_filecontent

def main_p2(target:str) -> int:
    input_data = get_filecontent(target)
    
    ranges : list[tuple[int,int]] = []
    ids : list[int] = []
    in_range_block = True
    
    for line in input_data :
        if line == '' :
            in_range_block = False
        elif in_range_block :
            start, end = line.split('-')
            ranges.append((int(start), int(end)))
        else :
            ids.append(int(line))

    ranges.sort(key=lambda t: t[0])
    ids.sort()

    # merge overlapping ranges
    merged_ranges   = []
    prev_start      = None
    perv_end        = None
    for r in ranges :
        start, end = r
        if prev_start is None or perv_end is None :
            prev_start = start
            perv_end = end
        else :
            if prev_start <= start and start <= perv_end :
                prev_start  = min(start, prev_start)
                perv_end    = max(end, perv_end)
            else :
                merged_ranges.append((prev_start, perv_end))
                prev_start = start
                perv_end = end
    else :
        merged_ranges.append((prev_start, perv_end))

    fresh_id_count = 0
    for r in merged_ranges :
        fresh_id_count += r[1] - r[0] + 1

    return fresh_id_count

if __name__ == "__main__" :

    #target = "src/input_ex.txt"
    target = "src/input.txt"

    out = main_p2(target)
    print(out)
