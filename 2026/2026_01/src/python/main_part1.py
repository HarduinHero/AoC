# Autor Harduin_Hero
# Advent of Code 2026 (https://adventofcode.com/)
# Puzzle 01

def get_filecontent(filename:str) -> list[str] :
    with open(filename, "r") as file :
        output = file.readlines()
    return output

def main_p1(target:str) -> int :
    input_data = get_filecontent(target)

    ids_counts = {}
    for element in input_data :
        if element in ids_counts.keys() : 
            ids_counts[element] += 1
        else :
            ids_counts[element] = 1

    val_pairs = [(k, v) for k, v in ids_counts.items()]
    val_pairs.sort(key = lambda elem: elem[1], reverse=True)

    largest3 = [int(elem[0].strip('\n')) for elem in val_pairs[0:3]]
    print(largest3)

    output = largest3[0] * largest3[1] * largest3[2]

    return output
    
if __name__ == "__main__" :

    #target = "src/input_ex.txt"
    target = "src/input.txt"

    out = main_p1(target)
    print(out)
