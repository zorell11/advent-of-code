with open('input.txt', 'r') as file:
    data = file.read().splitlines()

data = list(map(int, data))

counts = {}
for i in set(data):
    counts[i] = data.count(i)

sort = (sorted(counts, key=counts.get, reverse=True))

sol = 1
for i in sort[-3:]:
    sol *= i
print(sol)