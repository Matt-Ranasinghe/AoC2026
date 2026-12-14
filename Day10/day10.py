
from collections import deque
import heapq

directions: list[tuple[int, int]] = [(1,0),(0,1),(-1,0),(0,-1)]
type Grid = list[str]
big: int = 10**9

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


def key_positions(grid: Grid) -> tuple[list[tuple[int, int]],list[tuple[int, int]]]:
    starts: list[tuple[int, int]] = []
    ends: list[tuple[int, int]] = []
    for idx, row in enumerate(grid):
        for idy, char in enumerate(row):
            if(char == '@'):
                starts.append((idx, idy))
            if(char == 'S'):
                ends.append((idx, idy))
    return starts, ends


def BFS(grid: Grid, starts: list[tuple[int, int]]) -> int:
    result: int = 0
    seen: set[tuple[int, int]] = set()
    queue: deque[tuple[int, int]] = deque()
    for sx, sy in starts:
        queue.append((sx,sy))
        cur_result: int = 1
        size: int = 1
        seen.add((sx,sy))
        while(queue):
            x, y = queue.popleft()
            for direction in directions:
                cx, cy = direction[0] + x, direction[1] + y
                if(grid[cx][cy] != '#' and (cx, cy) not in seen):
                    if(grid[cx][cy] == 'S'):
                        result += cur_result
                        break
                    queue.append((cx, cy))
                    seen.add((cx, cy))
            size -= 1
            if(size == 0):
                cur_result += 1
                size = len(queue)           
        queue = deque()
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
        distance_metrics: list[list[int]] = reverse_BFS(grid, ends)
        result *= A_star_search(distance_metrics, starts)
    return result

def reverse_BFS(grid: Grid, ends: list[tuple[int, int]]) -> list[list[int]]:
    queue: deque[tuple[int, int]] = deque()
    n: int = len(grid)
    m: int = len(grid[0])
    dist: list[list[int]] = [[big] * m for _ in range(n)]
    for sx, sy in ends:
        queue.append((sx,sy))
        cur_level: int = 1
        size: int = 1
        dist[sx][sy] = 0
        while(queue):
            x, y = queue.popleft()
            for direction in directions:
                cx, cy = direction[0] + x, direction[1] + y
                if((grid[cx][cy] == '.' or grid[cx][cy] == '@') and dist[cx][cy] == big):
                    dist[cx][cy] = cur_level
                    queue.append((cx, cy))
            size -= 1
            if(size == 0):
                cur_level += 1
                size = len(queue)          
    return dist

def A_star_search(dist: list[list[int]], starts: list[tuple[int, int]]) -> int:
    pq = []
    max_start: int = 0
    seen: set[tuple] = set()
    for start in starts:
        max_start = max(dist[start[0]][start[1]], max_start)
    starting_stats = (max_start, max_start, 1, tuple(starts))
    heapq.heappush(pq, (starting_stats))
    while(pq):
        current_stats = heapq.heappop(pq)
        if(current_stats[3] in seen):
            continue
        seen.add(current_stats[3])
        for direction in directions:
            max_dist: int = 0
            new_robot_pos: list[tuple[int, int]] = []
            _, _, steps, positions = current_stats
            for robot_pos in positions:
                x, y = robot_pos
                new_solo_pos: tuple[int, int] = (x + direction[0], y + direction[1])
                new_dist = dist[new_solo_pos[0]][new_solo_pos[1]]
                if(new_dist < big):
                    new_robot_pos.append(new_solo_pos)
                    max_dist = max(new_dist, max_dist)
                else:
                    new_robot_pos.append((x, y))
                    max_dist = max(dist[x][y], max_dist)
            tuple_form: tuple = tuple(new_robot_pos)
            steps_taken: int = steps
            if(max_dist == 0):
                return steps_taken
            if(tuple_form not in seen):
                heapq.heappush(pq, (max_dist + steps_taken, max_dist, steps_taken + 1, tuple_form))
    return -1


if __name__ == "__main__":
    print(part1("day10.txt"))
    print(part2("day10.txt"))