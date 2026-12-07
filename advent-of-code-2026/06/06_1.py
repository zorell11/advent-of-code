import copy

with open('input.txt', 'r') as f:
    data = f.read().splitlines()

edges = {}
for instruction in data:
    light, lights = instruction.split('-')
    lights = lights.split(',')
    edges.setdefault(light, []).extend(lights)   
    for i in lights:
        edges.setdefault(i, []).append(light)

edges = dict(sorted(edges.items(), key=lambda x: len(x[1])))

while len(edges) !=1:
    for key in edges.keys():
        remove = key
        break
    del edges[remove]
    new_edges = {}
    for i,j in edges.items():
        if remove in j:
            j.remove(str(remove))
            new_edges[i] = j
        else:
            new_edges[i] = j

    edges = copy.deepcopy(new_edges)
    edges = dict(sorted(edges.items(), key=lambda x: len(x[1])))

print(edges.keys())