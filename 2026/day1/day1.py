import timeit
from collections import defaultdict

##########
# PART 1 #
##########

start_time = timeit.default_timer()
f = open("input.txt", 'r')
data = f.read().split("\n")
freqs = defaultdict(int)
for x in data: freqs[int(x)] += 1
rev_freqs = defaultdict(list)
for x in freqs:
    y = freqs[x]
    rev_freqs[y].append(x)

count = 3
prod = 1
for x in sorted(rev_freqs, reverse=True):
    end = False
    for y in rev_freqs[x]:
        prod *= y
        count -= 1
        if count == 0:
            end = True
            break
    if end: break
print("Part 1:", prod)
print(timeit.default_timer() - start_time)

##########
# PART 2 #
##########

start_time = timeit.default_timer()
f = open("input.txt", 'r')
data = f.read().split("\n")
freqs = defaultdict(int)
for x in data: freqs[int(x)] += 1
rev_freqs = defaultdict(list)
for x in freqs:
    y = freqs[x]
    rev_freqs[y].append(x)

count = 3
prod = 1
for x in sorted(rev_freqs):
    end = False
    for y in rev_freqs[x]:
        prod *= y
        count -= 1
        if count == 0:
            end = True
            break
    if end: break
print("Part 2:", prod)
print(timeit.default_timer() - start_time)