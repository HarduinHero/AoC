# Autor Harduin_Hero
# Advent of Code 2026 (https://adventofcode.com/)
# Puzzle 02

LOOKUP_TABLE = {}
WAYPOINTS = "roygbv"
for origin in WAYPOINTS :
    for dest in WAYPOINTS :
        k = (origin, dest)
        if origin == dest :
            LOOKUP_TABLE[k] = 6
        else :
            offset = WAYPOINTS.index(dest) - WAYPOINTS.index(origin)
            if offset > 0 :
                LOOKUP_TABLE[k] = offset
            else :
                LOOKUP_TABLE[k] = 6 + offset

def get_filecontent(filename:str) -> list[str] :
    with open(filename, "r") as file :
        output = [l.strip() for l in file.readlines()]
    return output

def main_p1(target:str) -> int :
    input_data = get_filecontent(target)[0]

    print(LOOKUP_TABLE)

    current_waypoint = 'r'
    dist = 0
    for instruction in input_data :
        dist += LOOKUP_TABLE[(current_waypoint, instruction)]
        current_waypoint = instruction
    
    return dist
    
if __name__ == "__main__" :

    target = "src/input_ex.txt"
    target = "src/input.txt"

    out = main_p1(target)
    print(out)
