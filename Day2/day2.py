def part1(filename: str) -> int:
    input: str
    with open(filename, "r") as file:
        input = file.read().strip('\n')
    conversion: dict[str:int] = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v':5}
    result: int = 0
    prev: str = 'r'
    for c in input:
        move: int = conversion[c] - conversion[prev]
        result += move if move > 0 else 6 + move
        prev = c
    return result

def part2(filename: str) -> int:
    input: str
    with open(filename, "r") as file:
        input = file.read().strip('\n')
    conversion: dict[str:int] = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v':5}
    frequency_table = [0,0,0,0,0,0]
    for c in input:
        frequency_table[conversion[c]] += 1
    first: int = 0
    while(frequency_table[first] == 0): first += 1
    result: int = frequency_table[first] * 6 - first
    frequency_table[first] = 0
    cur: int = first
    pointer: int = cur - 1
    while(cur != pointer):
        if(frequency_table[pointer] != 0):
            result += frequency_table[pointer] * 6 - ((6 + cur - pointer) % 6)
            frequency_table[pointer] = 0
            cur = pointer
        pointer = (pointer + 5) % 6

    return result

if __name__ == "__main__":
    print(part1("day2.txt"))
    print(part2("day2.txt"))