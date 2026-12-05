from queue import Queue

def part1(filename: str) -> int:
    commands: list[str]  = []
    with open(filename, 'r') as file:
        commands = file.read().strip().split(' ')
    commands = [command[1:-1] for command in commands]
    seen: set = set()
    DFS(commands, seen, 0, 0)
    result: int = 0
    listV = list(seen)
    for num in seen:
        result += num
    return result

def DFS(commands: list[str], seen: set, current_val: int, depth: int = 0) -> None:
    if(depth == 3): return
    new_val: int
    for command in commands:
        if(command == "oct"):
            new_val = octal_conversion(current_val)
        elif(command == "bksp"):
            new_val = current_val // 10
        elif("->" in command):
            str_val: str = ""
            for digit in str(current_val):
                if(digit == command[0]):
                    str_val = str_val + (command[3])
                else:
                    str_val = str_val + (digit)
            new_val = int(str_val)
        elif("/" in command):
            new_val = current_val // int(command[1])
            
        elif("*" in command):
            new_val = current_val * int(command[1])
        else:
            new_val = current_val * 10 + int(command)
        seen.add(new_val)
        DFS(commands, seen, new_val, depth + 1)

def octal_conversion(x: int) -> int:
    octal: int = 0
    factor: int = 1
    while(x > 0):
        octal += (x % 8) * factor
        x //= 8
        factor *= 10
    return octal

def part2(filename: str) -> int:
    commands: list[str]  = []
    with open(filename, 'r') as file:
        commands = file.read().strip().split(' ')
    commands = [command[1:-1] for command in commands]
    seen: set = set()
    BFS(commands, seen)
    result: int = 0
    listV = sorted(list(seen))
    for num in seen:
        result += num
    return result

def BFS(commands: list[str], seen: set) -> None:
    queue: Queue = Queue()
    queue.put(0)
    while(not queue.empty()):
        queue_pop: int = queue.get()
        for command in commands:
            local_val: int = queue_pop
            if(command == "oct"):
                local_val = octal_conversion(local_val)
            elif(command == "bksp"):
                local_val //= 10
            elif("->" in command):
                str_val: str = ""
                for digit in str(local_val):
                    if(digit == command[0]):
                        str_val = str_val + (command[3])
                    else:
                        str_val = str_val + (digit)
                local_val = int(str_val)
            elif("/" in command):
                local_val //= int(command[1]) 
            elif("*" in command):
                local_val *= int(command[1])
            else:
                local_val = local_val * 10 + int(command)
            if(local_val >= 10000 or local_val in seen): continue
            seen.add(local_val)
            queue.put(local_val)
    return

if __name__ == "__main__":
    print(part1("day5.txt"))
    print(part2("day5.txt"))