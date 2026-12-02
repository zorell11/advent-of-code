with open('input.txt', 'r') as file:
    data = file.read().splitlines()

data = list(map(int, data))

counts = {}
for i in set(data):
    counts[i] = data.count(i)

sol = 1
sort = (sorted(counts, key=counts.get, reverse=True))
for i in sort[:3]:
    sol *= i
print(sol)