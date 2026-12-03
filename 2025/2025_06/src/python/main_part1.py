# Autor Harduin_Hero
# Advent of Code 2025 (https://adventofcode.com/)
# Puzzle 06

def get_filecontent(filename:str) -> list[str] :
    with open(filename, "r") as file :
        output = [l.strip('\n') for l in file.readlines()]
    return output

def main_p1(target:str) -> int :
    input_data = get_filecontent(target)

    values = [[int(value) for value in e.split()] for e in input_data[0:-1]]
    operators = input_data[-1].split()
    results = [0 for _ in range(len(values[0]))]

    for i in range(len(values[0])) :
        for j in range(len(values)) :
            if operators[i] == '*' :
                if results[i] == 0 :
                    results[i] = 1
                results[i] *= values[j][i]

            elif operators[i] == '+' :
                results[i] += values[j][i]  

    return sum(results)
    
if __name__ == "__main__" :

    target = "src/input_ex.txt"
    target = "src/input.txt"

    out = main_p1(target)
    print(out)
