
def part1(filename: str = "test.txt") -> int:
    instructions: list[list[str]] = []
    with open(filename, "r") as file:
        while(True):
            line = file.readline().strip()
            if (not line):
                break
            instructions.append(line.split(' '))
    acc: int = 2026
    for instruction in instructions:
        acc = interpret_instruction(instruction, acc)
    return acc


def interpret_instruction(instruction: list[str], acc: int) -> int:
    length: int = len(instruction)
    if(length < 6):
        acc = add_or_sub(acc, instruction)
    elif(instruction[7] == '<'):
        if(acc < int(instruction[8])):
            acc = add_or_sub(acc, instruction)
    else:
        if(acc > int(instruction[8])):
            acc = add_or_sub(acc, instruction)
    return acc


def add_or_sub(acc, instruction) -> int:
    if(instruction[3] == "-"):
        acc = int(instruction[2]) - acc
    else:
        acc += int(instruction[4])
    return acc


def part2(filename: str = "test.txt") -> int:
    instructions: list[list[str]] = []
    with open(filename, "r") as file:
        while(True):
            line = file.readline().strip()
            if (not line):
                break
            instructions.append(line.split(' '))
    possible_results: set[int] = {2026}
    
    for instruction in reversed(instructions):
        possible_results = step_backwards(instruction, possible_results)

    return len(possible_results)

def step_backwards(instruction: list[str], current_results: set[int]) -> set[int]:
    next_results: set[int] = set()
    has_condition = len(instruction) > 5
    for acc in current_results:
        if(instruction[3] == "-"):
            inverted_acc = int(instruction[2]) - acc
        else:
            inverted_acc = acc - int(instruction[4])
        if not has_condition:
            next_results.add(inverted_acc)
            continue
        operation = instruction[7]
        threshold = int(instruction[8])
        if(check_condition(inverted_acc, operation, threshold)):
            next_results.add(inverted_acc)
        if(not check_condition(acc, operation, threshold)):
            next_results.add(acc)
    return next_results

def check_condition(value: int, operation: str, threshold: int) -> bool:
    if operation == ">":
        return value > threshold
    return value < threshold




if __name__ == "__main__":
    print(part1("day11.txt"))
    print(part2("day11.txt"))