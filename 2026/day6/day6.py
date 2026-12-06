import timeit
import math
from collections import defaultdict

##########
# PART 1 #
##########

start_time = timeit.default_timer()
f = open("input.txt", 'r')
data = f.read().split("\n")
connections = defaultdict(set)
nums = set()
for l in data:
    src, adj = l.split("-")
    src = int(src)
    nums.add(src)
    for x in adj.split(","):
        x = int(x)
        connections[src].add(x)
        connections[x].add(src)
        nums.add(x)

connections_by_degree = defaultdict(set)
for x in connections:
    connections_by_degree[len(connections[x])].add(x)

n = math.isqrt(len(nums))
grid = [[None for _ in range(n)] for _ in range(n)]
for k in range(2*n-1):
    for i in range(max(0, k-n+1), min(n-1, k)+1):
        j = k - i
        
        if (i, j) in [(0, 0), (n-1, 0), (0, n-1), (n-1, n-1)]: degree = 2
        elif i==0 or j==0 or i==n-1 or j==n-1: degree = 3
        else: degree = 4

        adj = []
        if i > 0: adj.append(grid[i-1][j])
        if j > 0: adj.append(grid[i][j-1])
        for x in connections_by_degree[degree]:
            valid = True
            for a in adj:
                if a not in connections[x]:
                    valid = False
                    break
            if valid:
                connections_by_degree[degree].remove(x)
                grid[i][j] = x
                break
# for row in grid:
#     print("-".join([str(x) for x in row]))
print("Part 1:", grid[n//2][n//2])
print(timeit.default_timer() - start_time)

##########
# PART 2 #
##########

import timeit
import math
from collections import defaultdict

start_time = timeit.default_timer()
f = open("input.txt", 'r')
data = f.read().split("\n")
connections = defaultdict(set)
nums = set()
for l in data:
    src, adj = l.split("-")
    src = int(src)
    nums.add(src)
    for x in adj.split(","):
        x = int(x)
        connections[src].add(x)
        connections[x].add(src)
        nums.add(x)

connections_by_degree = defaultdict(set)
for x in connections:
    connections_by_degree[len(connections[x])].add(x)

n = math.isqrt(len(nums))
grid = [[None for _ in range(n)] for _ in range(n)]
coordinate_map = {}
for k in range(2*n-1):
    for i in range(max(0, k-n+1), min(n-1, k)+1):
        j = k - i
        
        if (i, j) in [(0, 0), (n-1, 0), (0, n-1), (n-1, n-1)]: degree = 2
        elif i==0 or j==0 or i==n-1 or j==n-1: degree = 3
        else: degree = 4

        adj = []
        if i > 0: adj.append(grid[i-1][j])
        if j > 0: adj.append(grid[i][j-1])
        for x in connections_by_degree[degree]:
            valid = True
            for a in adj:
                if a not in connections[x]:
                    valid = False
                    break
            if valid:
                connections_by_degree[degree].remove(x)
                grid[i][j] = x
                coordinate_map[x] = (i, j)
                break

target_coordinate_map = {1: (47,30), 2: (29,59), 3: (56,35)}
target = 2026
end = False
for flip in [0, 1]:
    for rot in range(4):
        new_coordinate_map = {}
        for x in coordinate_map:
            i, j = coordinate_map[x]
            i2, j2 = i-n//2, j-n//2

            if rot==1: i2, j2 = j2, -i2
            elif rot==2: i2, j2 = -i2, -j2
            elif rot==3: i2, j2 = -j2, i2
            if flip==1: i2, j2 = i2, -j2

            i3, j3 = i2+n//2, j2+n//2
            new_coordinate_map[x] = (i3, j3)

        i, j = new_coordinate_map[1]
        offset = (target_coordinate_map[1][0]-i, target_coordinate_map[1][1]-j)
        c2, c3 = new_coordinate_map[2], new_coordinate_map[3]
        if (c2[0]+offset[0], c2[1]+offset[1]) == target_coordinate_map[2] and (c3[0]+offset[0], c3[1]+offset[1]) == target_coordinate_map[3]:
            print("Part 2:", (new_coordinate_map[target][0]+offset[0], new_coordinate_map[target][1]+offset[1]))
            end = True
            break
    if end: break
print(timeit.default_timer() - start_time)