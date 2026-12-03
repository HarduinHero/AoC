# Autor Harduin_Hero
# Advent of Code 2025 (https://adventofcode.com/)
# Puzzle 05

def get_filecontent(filename:str) -> list[str] :
    with open(filename, "r") as file :
        output = [l.strip() for l in file.readlines()]
    return output

def main_p1(target:str) -> int :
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

    print(f'Ranges merging ratio : {len(ranges) / len(merged_ranges)}')

    current_range_index = 0
    fresh_counter = 0
    for elem in ids :
        current_range = merged_ranges[current_range_index]
        while elem > current_range[1] and current_range_index < len(merged_ranges) -1 :
            current_range_index += 1
            current_range = merged_ranges[current_range_index]
                  
        if current_range[0] <= elem and elem <= current_range[1] :
            fresh_counter += 1
            print(f'{elem} in range {current_range}')

    return fresh_counter
    
if __name__ == "__main__" :

    target = "src/input_ex.txt"
    target = "src/input.txt"

    out = main_p1(target)
    print(out)
