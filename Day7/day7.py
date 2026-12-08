import numpy as np

def part1(filename: str) -> tuple[int, int]:
    instructions: set[str] = set()
    points: dict[str:tuple[int,int]] = {}
    with open(filename, "r") as file:
        while(True):
            line = file.readline().strip()
            if(not line):
                break
            parts: list[str] = line.split(' ')
            if(',' in parts[-1]):
                x, y = parts[-1].split(',')
                points[parts[0]] = (int(x),int(y))
            else:
                instructions.add(line)
                points[parts[0]] = (-1,-1)
    instruction_removal = []
    while(points["SHOVEL"] == (-1,-1)):
        for instruction in instructions:
            instruction_parts: list[str] = instruction.split(' ')
            if(instruction_parts[2] == "between"):
                if(instruction_parts[3] not in points.keys() or instruction_parts[5] not in points.keys()):
                    instruction_removal.append(instruction)
                
                elif(points[instruction_parts[3]] != (-1, -1) and points[instruction_parts[5]] != (-1, -1)):
                    (sum_x, sum_y) = tuple(np.add(points[instruction_parts[3]], points[instruction_parts[5]]))
                    x, y = sum_x // 2, sum_y // 2
                    points[instruction_parts[0]] = (x, y)
                    instruction_removal.append(instruction)
            elif(instruction_parts[4] not in points.keys()):
                instruction_removal.append(instruction)
            
            elif(points[instruction_parts[4]] != (-1, -1)):
                cx, cy = instruction_parts[2].split(',')
                ref_x, ref_y = points[instruction_parts[4]]
                x, y = int(cx) + ref_x, int(cy) + ref_y
                points[instruction_parts[0]] = (x, y)
                instruction_removal.append(instruction)
            
        for remove in instruction_removal:
            instructions.discard(remove)
    return points["SHOVEL"]

# def part2(filename: str) -> tuple[int, int]:
#     instructions: set[str] = set()
#     points: dict[str:tuple[int,int] | None] = {}
#     with open(filename, "r") as file:
#         while(True):
#             line = file.readline().strip()
#             if(not line):
#                 break
#             parts: list[str] = line.split(' ')
#             if(',' in parts[-1]):
#                 x, y = parts[-1].split(',')
#                 points[parts[0]] = (int(x),int(y))
#             else:
#                 instructions.add(line)
#                 if(parts[0] not in points.keys()):
#                     points[parts[0]] = None
#                 if(parts[2] == 'between'):
#                     if(parts[3] not in points.keys()):
#                         points[parts[3]] = None
#                     if(parts[5] not in points.keys()):
#                         points[parts[5]] = None
#                 elif(parts[4] not in points.keys()):
#                     points[parts[4]] = None
#     instruction_removal = []
#     while(points["X"] is None):
#         for instruction in instructions:
#             instruction_parts: list[str] = instruction.split(' ')
#             p0 = instruction_parts[0]
#             if(instruction_parts[2] == "between"):
#                 p1, p2 = instruction_parts[3], instruction_parts[5]
#                 if(points[p1] is not None and points[p2] is not None):
#                     (sum_x, sum_y) = tuple(np.add(points[p1], points[p2]))
#                     x, y = sum_x // 2, sum_y // 2
#                     points[p0] = (x, y)
#                     instruction_removal.append(instruction)
#                 elif (points[p0] is not None and points[p2] is not None):
#                     points[p1] = (2 * points[p0][0] - points[p2][0], 2 * points[p0][1] - points[p2][1])
#                     instruction_removal.append(instruction)
#                 elif (points[p0] is not None and points[p1] is not None):
#                     points[p2] = (2 * points[p0][0] - points[p1][0], 2 * points[p0][1] - points[p1][1])
#                     instruction_removal.append(instruction)
#             else:
#                 p1 = instruction_parts[4]
#                 if (points[p1] is not None):
#                     cx, cy = instruction_parts[2].split(',')
#                     ref_x, ref_y = points[p1]
#                     x, y = int(cx) + ref_x, int(cy) + ref_y
#                     points[p0] = (x, y)
#                     instruction_removal.append(instruction)
#                 elif (points[p0] is not None):
#                     cx, cy = instruction_parts[2].split(',')
#                     ref_x, ref_y = points[p0]
#                     x, y = ref_x - int(cx), ref_y - int(cy)
#                     points[p1] = (x, y)
#                     instruction_removal.append(instruction)
#         if(len(instruction_removal) < 1): break
#         for remove in instruction_removal:
#             instructions.discard(remove)
#         instruction_removal.clear()
#     print(instructions)
#     return points["X"]

if __name__ == "__main__":
    x, y = part1("day7.txt")
    print(f"{x},{y}")
    x2, y2 = part2("day7.txt")
    print(f"{x2},{y2}")