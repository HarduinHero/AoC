# Autor Harduin_Hero
# Advent of Code 2026 (https://adventofcode.com/)
# Puzzle 03

def get_filecontent(filename:str) -> list[str] :
    with open(filename, "r") as file :
        output = [l.strip() for l in file.readlines()]
    return output

def main_p1(target:str) -> int :
    input_data = get_filecontent(target)

    square_count = 0
    for y0 in range(len(input_data)) :
        for x0 in range(len(input_data[y0])) :
            cell_x0y0 = input_data[y0][x0]
            if cell_x0y0 == '#' :
                for x1 in range(x0+1, len(input_data[y0])) :
                    cell_x1y0 = input_data[y0][x1]
                    if cell_x1y0 == "#" :
                        w = x1 - x0
                        cell_x0y1 = input_data[y0+w][x0] if y0+w < len(input_data) else None
                        cell_x1y1 = input_data[y0+w][x0+w] if y0+w < len(input_data) and x0+w < len(input_data[y0+w]) else None
                        if cell_x1y1 is not None and cell_x0y1 is not None and cell_x1y1 == "#" and cell_x0y1 == "#" :
                            print(y0, x0, y0+w, x0+w)
                            square_count += 1                                                       

    return square_count
    
if __name__ == "__main__" :

    target = "src/examples/input_ex_5_1.txt"
    target = "src/input.txt"

    out = main_p1(target)
    print(out)
