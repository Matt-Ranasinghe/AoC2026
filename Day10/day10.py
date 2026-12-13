
from queue import Queue

directions: list[tuple[int, int]] = [(1,0),(0,1),(-1,0),(0,-1)]
type Grid = list[str]

def part1(filename: str = "test.txt") -> int:
    grids: list[Grid] = []
    with open(filename, "r") as file:
        grid_count = 0
        grids.append([])
        while(True):
            line = file.readline()
            if(not line):
                break
            line = line.strip()
            if(line):
                grids[grid_count].append(line)
            else:
                grid_count += 1
                grids.append([])
    result: int = 1
    for grid in grids:
        starts, _ = key_positions(grid)
        result *= BFS(grid, starts)
    return result


def key_positions(grid: Grid) -> tuple[list[tuple[int, int]],list[int]]:
    starts: list[tuple[int, int]] = []
    ends: list[int] = []
    for idx, row in enumerate(grid):
        for idy, char in enumerate(row):
            if(char == '@'):
                starts.append((idx, idy))
            if(char == 'S'):
                ends.append(idx)
                ends.append(idy)
    return starts, ends


def BFS(grid: Grid, starts: list[tuple[int, int]]) -> int:
    result: int = 0
    seen: set[tuple[int, int]] = set()
    queue: Queue[tuple[int, int]] = Queue()
    for sx, sy in starts:
        queue.put((sx,sy))
        cur_result: int = 1
        size: int = 1
        seen.add((sx,sy))
        while(not queue.empty()):
            x, y = queue.get()
            for direction in directions:
                cx, cy = direction[0] + x, direction[1] + y
                if(grid[cx][cy] != '#' and (cx, cy) not in seen):
                    if(grid[cx][cy] == 'S'):
                        result += cur_result
                        break
                    queue.put((cx, cy))
                    seen.add((cx, cy))
            size -= 1
            if(size == 0):
                cur_result += 1
                size = queue.qsize()            
        queue = Queue()
        seen.clear()
    return result

def part2(filename: str = "test.txt") -> int:
    grids: list[Grid] = []
    with open(filename, "r") as file:
        grid_count = 0
        grids.append([])
        while(True):
            line = file.readline()
            if(not line):
                break
            line = line.strip()
            if(line):
                grids[grid_count].append(line)
            else:
                grid_count += 1
                grids.append([])
    result: int = 1
    for grid in grids:
        starts, ends = key_positions(grid)
        result *= BFS2(grid, starts, ends)
    return result

def BFS2(grid: Grid, starts: list[tuple[int, int]], ends: list[int]) -> int:
    result: int = 1
    seen: set[tuple] = set()
    queue: Queue[list[int]] = Queue()
    combine_starts: list[int] = []
    for sx, sy in starts:
        combine_starts.append(sx)
        combine_starts.append(sy)
    starts_tuple: tuple = tuple(combine_starts)      
    size: int = 1
    seen.add(starts_tuple)
    queue.put(combine_starts)
    while(not queue.empty()):
        robot_pos: list[int] = queue.get()
        for direction in directions:
            pos_copy = robot_pos.copy()
            changes: tuple = change_dist(pos_copy, direction, grid)
            if(changes not in seen):
                if(all_finished(pos_copy, grid)):
                    return result
                queue.put(pos_copy)
                seen.add(changes)
        size -= 1
        if(size == 0):
            result += 1
            size = queue.qsize()          
    return -1

def change_dist(robot_pos: list[int], direction: tuple[int, int], grid: Grid) -> tuple:
    for i in range(0, len(robot_pos), 2):
        if(grid[robot_pos[i] + direction[0]][robot_pos[i + 1] + direction[1]] != '#'):
            robot_pos[i] += direction[0]
            robot_pos[i + 1] += direction[1]
    return tuple(robot_pos)

def all_finished(robot_pos: list[int], grid: Grid) -> bool:
    for i in range(0, len(robot_pos), 2):
        if(grid[robot_pos[i]][robot_pos[i + 1]] != 'S'):
            return False
    return True

if __name__ == "__main__":
    print(part1("day10.txt"))
    print(part2())