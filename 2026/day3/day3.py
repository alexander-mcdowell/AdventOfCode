import timeit

##########
# PART 1 #
##########

start_time = timeit.default_timer()
f = open("input.txt", 'r')
data = f.read().split("\n")
corners = set()
n, m = len(data), len(data[0])
count = 0
for i in range(n):
    for j in range(m):
        if data[i][j] == ".": continue
        # Set as upper-left
        for s in range(1, n):
            valid = True
            for p in [(i, j + s), (i + s, j), (i + s, j + s)]:
                if not (0 <= p[0] < n and 0 <= p[1] < m) or data[p[0]][p[1]]==".":
                    valid = False
                    break
            if valid: count += 1
print("Part 1:", count)
print(timeit.default_timer() - start_time)

##########
# PART 2 #
##########

start_time = timeit.default_timer()
f = open("input.txt", 'r')
data = f.read().split("\n")
corners = []
n, m = len(data), len(data[0])
for i in range(n):
    for j in range(m):
        if data[i][j] == "#": corners.append((i, j))

squares = set()
for i in range(1, len(corners)):
    p1 = corners[i]
    for j in range(i):
        p2 = corners[j]
        # I + Ji
        delta = (p2[0] - p1[0], p2[1] - p1[1])

        valid = True
        square = [p1]
        for _ in range(3):
            square.append(p2)
            delta = (-delta[1], delta[0])
            p3 = (p2[0] + delta[0], p2[1] + delta[1])
            if not (0 <= p3[0] < n and 0 <= p3[1] < m) or data[p3[0]][p3[1]]==".":
                valid = False
                break
            p2 = p3
        if valid and p2 == p1:
            square.sort(key=lambda x: x[1]); square.sort(key=lambda x: x[0])
            squares.add(tuple(square))
print("Part 2:", len(squares))
print(timeit.default_timer() - start_time)