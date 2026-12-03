
def part1(filename: str):
    grid: list[str] = []
    with open(filename, 'r') as file:
        while True:
            line: str = file.readline()
            if not line:
                break
            grid.append(line.strip())

    n: int = len(grid)
    m: int = len(grid[0])
    result: int = 0
    for i in range(n):
        for j in range(m):
            if(grid[i][j] == '#'):
                offset: int = 1
                while(i + offset < n and j + offset < m):
                    if(grid[i + offset][j] == '#' and grid[i][j + offset] == '#' and grid[i + offset][j + offset] == '#'):
                        result += 1
                    offset += 1
    return result


def part2(filename: str):
    grid: list[str] = []
    with open(filename, 'r') as file:
        while True:
            line: str = file.readline()
            if not line:
                break
            grid.append(line.strip())

    n: int = len(grid)
    m: int = len(grid[0])
    result: int = 0
    for i in range(n):
        for j in range(m):
            if(grid[i][j] == '#'):
                for x1 in range(1, min(n - i, m - j)):
                    max_y1 = min(n - 1 - i - x1, j)
                    for y1 in range(0, max_y1 + 1):
                        p2 = grid[i + y1][j + x1]
                        p3 = grid[i + x1][j - y1]
                        p4 = grid[i + y1 + x1][j + x1 - y1]
                        if(p2 == '#' and p3 == '#' and p4 == '#'):
                            result += 1
    return result

if __name__ == "__main__":
    print(part1("day3.txt"))
    print(part2("day3.txt"))