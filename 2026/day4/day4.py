import timeit

##########
# PART 1 #
##########

start_time = timeit.default_timer()
f = open("input.txt", 'r')
data = f.read().split("\n")
total = 0
for pattern in data:
    n = len(pattern)
    end = False
    for l in range(1, n+1):
        substrs = []
        for i in range(n//l):
            substrs.append(pattern[l*i:min(n, l*(i+1))])
        if n%l!=0: substrs.append(pattern[l*(n//l):])

        s = []
        valid = True
        for i in range(l):
            available = set()
            for j in range(len(substrs)):
                if i < len(substrs[j]): available.add(substrs[j][i])
            if len(available)==1: s.append(list(available)[0])
            elif (len(available)==2 and "?" in available):
                available.remove("?")
                s.append(list(available)[0])
            else:
                valid = False
                break
        if valid:
            s = "".join(s)
            total += l
            break
print("Part 1:", total)
print(timeit.default_timer() - start_time)

##########
# PART 2 #
##########

start_time = timeit.default_timer()
f = open("input.txt", 'r')
pattern = f.read().replace("\n", "")
n = len(pattern)
end = False
for l in range(1, n+1):
    substrs = []
    for i in range(n//l):
        substrs.append(pattern[l*i:min(n, l*(i+1))])
    if n%l!=0: substrs.append(pattern[l*(n//l):])

    s = []
    valid = True
    for i in range(l):
        available = set()
        for j in range(len(substrs)):
            if i < len(substrs[j]): available.add(substrs[j][i])
        if len(available)==1: s.append(list(available)[0])
        elif (len(available)==2 and "?" in available):
            available.remove("?")
            s.append(list(available)[0])
        else:
            valid = False
            break
    if valid:
        s = "".join(s)
        total = l
        break
print("Part 2:", total)
print(timeit.default_timer() - start_time)