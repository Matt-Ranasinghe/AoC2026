from collections import Counter

def part1(file_name: str) -> int:
    lines: list[str] = []
    with open(file_name, "r") as file:
        lines = file.read().split('\n')
    most_common_numbers = Counter(lines).most_common(3)
    result: int = 1
    for id, _ in most_common_numbers:
        result *= int(id)
    return result

def part2(file_name: str) -> int:
    lines: list[str] = []
    with open(file_name, "r") as file:
        lines = file.read().split('\n')
    least_common_numbers = Counter(lines).most_common()[:-4:-1]
    result: int = 1
    for id, _ in least_common_numbers:
        result *= int(id)
    return result

if __name__ == "__main__":
    print(part1("day1.txt"))
    print(part2("day1.txt"))