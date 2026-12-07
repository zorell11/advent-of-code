with open('input.txt', 'r') as f:
    data = f.read().splitlines()

locations = {}
queue = []
for line in data:
    queue.append(line.split(' '))

while 'SHOVEL' not in locations:

    instruction = queue.pop(0)
    if 'at' in instruction:
        locations[instruction[0]] = tuple(map(int, instruction[3].split(',')))
    elif 'from' in instruction:
        if instruction[-1] in locations:
            coordinates = instruction[2].split(',')
            value1 = int(locations[instruction[-1]][0]) + int(coordinates[0])
            value2 = int(locations[instruction[-1]][1]) + int(coordinates[1])
            locations[instruction[0]] = (value1, value2)
        else:
            queue.append(instruction)
    elif 'between' in instruction:
        if instruction[3] not in locations or instruction[5] not in locations:
            queue.append(instruction)
        else:
            dist1 = locations[instruction[3]][0] - locations[instruction[5]][0]
            dist2 = locations[instruction[3]][1] - locations[instruction[5]][1]
            value1 = locations[instruction[3]][0] - dist1//2
            value2 = locations[instruction[3]][1] - dist2//2
            locations[instruction[0]] = (value1, value2)
    else:
        queue.append(instruction)

print(locations['SHOVEL'])
