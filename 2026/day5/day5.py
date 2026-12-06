import timeit
from collections import deque

##########
# PART 1 #
##########

start_time = timeit.default_timer()
f = open("input.txt", 'r')
buttons = f.read().split(" ")

def eval_instruction(inst, val=0):
    if inst[1] == "*":
        val *= int(inst[2:-1])
    elif inst[1] == "/":
        val //= int(inst[2:-1])
    elif inst[2:4] == "->":
        src, target = int(inst[1]), int(inst[4])
        if val == src: val = target
        else:
            new_val = 0
            x, y = val, 1
            while x != 0:
                z = target if (x%10 == src) else x%10
                new_val += y*z
                x, y = x//10, y*10
            val = new_val
    elif inst[1:4] == "oct":
        oct_val = 0
        x, y = val, 1
        while x != 0:
            oct_val += (x%8) * y
            x, y = x//8, y*10
        val = oct_val
    elif inst[1:5] == "bksp":
        val //= 10
    else:
        val = 10*val + int(inst[1:-1])
    return val

seen = set()
depth = 3
total = 0
queue = deque([(0, 0)])
while len(queue) != 0:
    d, val = queue.popleft()
    
    if val in seen: continue
    total += val
    seen.add(val)

    if d == depth: continue
    for button in buttons:
        x = eval_instruction(button, val)
        if x == val: continue
        queue.append((d+1, x))
print("Part 1:", total)
print(timeit.default_timer() - start_time)

##########
# PART 2 #
##########

start_time = timeit.default_timer()
f = open("input.txt", 'r')
buttons = f.read().split(" ")

def eval_instruction(inst, val=0):
    if inst[1] == "*":
        val *= int(inst[2:-1])
    elif inst[1] == "/":
        val //= int(inst[2:-1])
    elif inst[2:4] == "->":
        src, target = int(inst[1]), int(inst[4])
        if val == src: val = target
        else:
            new_val = 0
            x, y = val, 1
            while x != 0:
                z = target if (x%10 == src) else x%10
                new_val += y*z
                x, y = x//10, y*10
            val = new_val
    elif inst[1:4] == "oct":
        oct_val = 0
        x, y = val, 1
        while x != 0:
            oct_val += (x%8) * y
            x, y = x//8, y*10
        val = oct_val
    elif inst[1:5] == "bksp":
        val //= 10
    else:
        val = 10*val + int(inst[1:-1])
    return val

seen = set()
depth = 20
M = 10000
total = 0
queue = deque([(0, 0)])
while len(queue) != 0:
    d, val = queue.popleft()
    
    if val in seen: continue
    total += val
    seen.add(val)

    if d == depth: continue
    for button in buttons:
        x = eval_instruction(button, val)
        if x == val or x >= M: continue
        queue.append((d+1, x))
print("Part 2:", total)
print(timeit.default_timer() - start_time)