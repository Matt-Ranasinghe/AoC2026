

def part1(filename: str) -> int:
    lines: list[str] = []
    with open(filename, "r") as file:
        while True:
            line = file.readline().strip()
            if not line:
                break
            lines.append(line)
    result: int = 0
    for barcode in lines:
        letter_count: int = 0
        for char in barcode:
            if(char != '?'): letter_count += 1
        if(letter_count <= 1):
            result += 1
            continue
        result += find_smallest_barcode(barcode)
    return result

def find_smallest_barcode(barcode: str) -> int:
    n = len(barcode)
    char: str = '-'
    stop: bool = False
    for i in range(1, n):
        for j in range(0, i):
            char = '-'
            for k in range(j, n, i):
                if(barcode[k] != '?'):
                    if(char == '-'): char = barcode[k]
                    elif(char != barcode[k]):
                        stop = True
                        break
            if(stop):
                break
        if(not stop): return i
        else: stop = False
    return n

def part2(filename: str) -> int:
    input_str: str = ""
    with open(filename, "r") as file:
        input_str = "".join(line.strip() for line in file)
    return find_smallest_barcode(input_str)

if __name__ == "__main__":
    print(part1("day4.txt"))
    print(part2("day4.txt"))