waypoints = "roygbv"

with open('output.txt', 'r') as f:
    program = f.read()

def distance(a, b):
    source_index = waypoints.index(a)
    dest_index = waypoints.index(b)
    distance = (dest_index - source_index) % len(waypoints)
    return distance

signs = list(set(program))
actual_waypoint = waypoints[0]
total = 0
total += len(waypoints) * program.count(actual_waypoint)

for _ in range(len(set(program))-1):
    signs.pop(signs.index(actual_waypoint))
    max_distance, result = 0, None
    
    for sign in signs:
        dist = distance(actual_waypoint, sign)
        if dist > max_distance:
            max_distance, result = dist, sign
    total += max_distance + (len(waypoints) * (program.count(result)-1))
    actual_waypoint = result

print(total)