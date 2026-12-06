from math import sqrt

def part1(filename: str) -> str:
    adj_matrix: dict[str:set[str]] = {}
    with open (filename, "r") as file:
        while(True):
            line = file.readline().strip()
            if(not line): break
            adj_split = line.split('-')
            adj_matrix[adj_split[0]] = set([nodes for nodes in adj_split[1].split(',')])

    complete_adj_matrix: dict[str:set[str]] = adj_matrix.copy()
    for key, adj in adj_matrix.items():
        for node in adj:
            if(node not in complete_adj_matrix):
                complete_adj_matrix[node] = set()
            complete_adj_matrix[node].add(key)
    adj_matrix.clear()
    
    remove_node: list[str] = []
    while(len(complete_adj_matrix) > 1):
        for key, adj in complete_adj_matrix.items():
            if(len(adj) <= 2):
                remove_node.append(key)
        for adj in complete_adj_matrix.values():
            for node in remove_node:
                adj.discard(node)
        for node in remove_node:
            complete_adj_matrix.pop(node)
        remove_node.clear()

    return str(next(iter(complete_adj_matrix)))

def part2(filename: str) -> tuple[str,str]:
    adj_matrix: dict[str:set[str]] = {}
    with open (filename, "r") as file:
        while(True):
            line = file.readline().strip()
            if(not line): break
            adj_split = line.split('-')
            adj_matrix[adj_split[0]] = set([nodes for nodes in adj_split[1].split(',')])

    filled_adj_matrix: dict[str:set[str]] = adj_matrix.copy()
    for key, adj in adj_matrix.items():
        for node in adj:
            if(node not in filled_adj_matrix):
                filled_adj_matrix[node] = set()
            filled_adj_matrix[node].add(key)
    adj_matrix = filled_adj_matrix
    
    current_node = "-1"
    for key, adj in filled_adj_matrix.items():
        if(len(adj) == 2):
            current_node = key
            break

    side: int = int(sqrt(len(filled_adj_matrix)))
    grid: list[list[str]] = [['-' for _ in range(side)] for _ in range(side)]
    rotate: list[tuple[int, int]] = [(1,0),(0,1),(-1,0),(0,-1)]
    rotate_idx = 0
    x, y = 0, 0
    removal: list[str] = []
    seen: set[str] = set()
    key_indexes: dict[str:tuple[int,int]] = {}
    key_values: list[str] = ["1", "2", "3", "2026"]
    count: int = 0
    check_wall = False
    check_node_neighbors: set[str] = set()
    for _ in range(len(filled_adj_matrix)):
        removal.append(current_node)
        seen.add(current_node)
        count += 1
        grid[x][y] = current_node
        if(count == 3):
            check_node_neighbors = filled_adj_matrix[current_node].copy()
        if(current_node in key_values):
            key_indexes[current_node] = (x, y)
        
        cx, cy = x + rotate[rotate_idx][0], y + rotate[rotate_idx][1]
        if(cx >= side or cx < 0 or cy >= side or cy < 0 or grid[cx][cy] != "-"):
            if rotate_idx < 3:
                rotate_idx += 1
            else:
                rotate_idx = 0
                for key, adj in filled_adj_matrix.items():
                    if(key not in seen):
                        for node in removal:
                            adj.discard(node)
                removal.clear()
                count = 0
                check_wall = True

            x, y = x + rotate[rotate_idx][0], y + rotate[rotate_idx][1]  
        else:
            x, y = cx, cy
        min_adj: int = 1000
        next_node: str = ""
        unvisited = [adj for adj in filled_adj_matrix[current_node] if adj not in seen]
        for adj in unvisited:
            if count == 1 and check_node_neighbors and len(unvisited) > 1 and adj not in check_node_neighbors:
                continue
            if len(filled_adj_matrix[adj]) < min_adj:
                min_adj = len(filled_adj_matrix[adj])
                next_node = adj  
        current_node = next_node
    anchors = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }
            
    return  find_world_coords(key_indexes, anchors, "2026")


def find_world_coords(grid_pos: dict[str, tuple[int, int]],anchors: dict[str, tuple[int, int]],target_id: str) -> tuple[int, int]:
    r1, c1 = grid_pos["1"]
    r2, c2 = grid_pos["2"]
    r3, c3 = grid_pos["3"]

    X1, Y1 = anchors["1"]
    X2, Y2 = anchors["2"]
    X3, Y3 = anchors["3"]

    dr2, dc2 = r2 - r1, c2 - c1
    dr3, dc3 = r3 - r1, c3 - c1

    dX2, dY2 = X2 - X1, Y2 - Y1
    dX3, dY3 = X3 - X1, Y3 - Y1

    det = dr2 * dc3 - dc2 * dr3
    ax = (dX2 * dc3 - dc2 * dX3) // det
    bx = (dr2 * dX3 - dX2 * dr3) // det
    ay = (dY2 * dc3 - dc2 * dY3) // det
    by = (dr2 * dY3 - dY2 * dr3) // det

    rt, ct = grid_pos[target_id]
    dr = rt - r1
    dc = ct - c1

    return X1 + ax * dr + bx * dc, Y1 + ay * dr + by * dc

if __name__ == '__main__':
    print(part1("day6.txt"))
    x, y = part2("day6.txt")
    print(str(x) + "," + str(y))