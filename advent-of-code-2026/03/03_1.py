with open('input.txt', 'r') as f:
    data = f.read().splitlines()

positions = set()

for row in range(len(data)):
    for column in range(len(data[0])):
        if data[row][column] == '#':
            positions.add((row,column))

squares = 0
for i in range(len(data)):
    for j in range(len(data[0])):
        if data[i][j] == '#':
            for z in range(j+1, len(data[0])):
                if data[i][z] == '#':
                    edge = z - j
                    if ((i+edge,j)) in positions and ((i+edge,j+edge)) in positions:
                        squares += 1
print(squares)