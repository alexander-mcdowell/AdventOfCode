import timeit
from collections import defaultdict

##########
# PART 1 #
##########

start_time = timeit.default_timer()
f = open("input.txt", 'r')
program = f.read().split("\n")[0]
waypoints = "roygbv"
index = 0
dist = 0
for c in program:
    next = waypoints.index(c)
    if next <= index: dist += next + len(waypoints) - index
    else: dist += next-index
    index = next
print("Part 1:", dist)
print(timeit.default_timer() - start_time)

##########
# PART 2 #
##########

start_time = timeit.default_timer()
f = open("input.txt", 'r')
program = f.read().split("\n")[0]

waypoints = "roygbv"
freqs = defaultdict(int)
for c in program: freqs[c] += 1
    
index = 0
dist = 0
s = ""
for i in range(len(program)):
    best_dist, best_index = 0, None
    for c in freqs:
        if freqs[c] == 0: continue
        next = waypoints.index(c)
        if next <= index: x = next + len(waypoints) - index
        else: x = next-index
        if x > best_dist:
            best_dist = x
            best_index = next
    s += waypoints[best_index]
    dist, index = dist + best_dist, best_index
    freqs[waypoints[index]] -= 1
print("Part 2:", dist)
print(timeit.default_timer() - start_time)