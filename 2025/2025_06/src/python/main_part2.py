# Autor Harduin_Hero
# Advent of Code 2025 (https://adventofcode.com/)
# Puzzle 06

from main_part1 import get_filecontent

def main_p2(target:str) -> int:
    input_data = get_filecontent(target)
    
    ### Parse Operators and find spacing
    operators = input_data[-1]
    parsed_operators : list[tuple[str, int, int]] = [] # (operator, index, offset)
    current_operator = None
    current_pos = 0
    current_offset = 0
    for index, char in enumerate(operators) :
        if char == "*" or char == "+" :
            if current_operator is not None :
                parsed_operators.append((current_operator, current_pos, current_offset-1))
            current_operator = char
            current_pos = index
            current_offset = 0
        else :
            current_offset += 1
    else :
        parsed_operators.append((current_operator, current_pos, current_offset)) # type: ignore

    ### Split Values and calculate
    output = 0
    raw_values = input_data[0:-1]
    for op, index, offset in parsed_operators :
        str_values = ['' for _ in range(offset+1)]
        for line_index in range(len(raw_values)) :
            for col, char in enumerate(raw_values[line_index][index:index+offset+1]) :
                str_values[col] += char
        print(op, index, offset)
        print(str_values)

        int_values = [int(v) for v in str_values]
        result = 1
        if op == '*' :
            for v in int_values :
                result *= v
        if op == '+' :
            result = sum(int_values)
        print(result)
        output += result

    return output

if __name__ == "__main__" :

    target = "src/input_ex.txt"
    target = "src/input.txt"

    out = main_p2(target)
    print(out)
