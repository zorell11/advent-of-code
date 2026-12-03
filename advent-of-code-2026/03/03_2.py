with open('input.txt', 'r') as f:
    data = f.read().splitlines()

positions = set()

for row in range(len(data)):
    for column in range(len(data[0])):
        if data[row][column] == '#':
            positions.add((row,column))

solution = set()

for A in positions:
    for B in positions:
        if A != B:
            vectorX, vectorY = A[0]-B[0], A[1]-B[1]
            for x, y in ((-vectorY, vectorX), (vectorY, -vectorX)):
                C = ((A[0]+x), (A[1]+y))
                D = ((B[0]+x), (B[1]+y))
                if C in positions and D in positions:
                    solution.add(tuple(sorted((A, B, C, D))))

print(len(solution))