# Autor Harduin_Hero
# Advent of Code 2025 (https://adventofcode.com/)
# Puzzle 07

def get_filecontent(filename:str) -> list[str] :
    with open(filename, "r") as file :
        output = [l.strip() for l in file.readlines()]
    return output

def main_p1(target:str) -> int :
    input_data = get_filecontent(target)

    previous_line = input_data[0]
    split_count = 0

    for i in range(1, len(input_data)) :
        print(input_data[i])
        for j in range(len(input_data[i])) :
            

    return 0
    
if __name__ == "__main__" :

    target = "src/input.txt"
    target = "src/input_ex.txt"

    out = main_p1(target)
    print(out)
