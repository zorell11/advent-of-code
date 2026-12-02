waypoints = "roygbvroygbv"

with open('output.txt', 'r') as f:
    program = f.read()

total = 0
start = waypoints[0]

for p in program:
    if start == p:
        actual_waypoints = waypoints[waypoints.index(start)+1:]
        total += 1
    else:
        actual_waypoints = waypoints[waypoints.index(start):]

    total += actual_waypoints.index(p)
    start = p

print(total)