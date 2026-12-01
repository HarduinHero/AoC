# Autor Harduin_Hero
# Advent of Code 2026 (https://adventofcode.com/)
# Puzzle 01

from main_part1 import get_filecontent

def main_p2(target:str) -> int:
    input_data = get_filecontent(target)

    ids_counts = {}
    for element in input_data :
        if element in ids_counts.keys() : 
            ids_counts[element] += 1
        else :
            ids_counts[element] = 1

    val_pairs = [(k, v) for k, v in ids_counts.items()]
    val_pairs.sort(key = lambda elem: elem[1], reverse=False)
    

    smalles3 = [int(elem[0].strip('\n')) for elem in val_pairs[0:3]]
    print(smalles3)

    output = smalles3[0] * smalles3[1] * smalles3[2]

    return output

if __name__ == "__main__" :

    #target = "src/input_ex.txt"
    target = "src/input.txt"

    out = main_p2(target)
    print(out)
