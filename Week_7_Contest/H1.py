import sys
input_data = sys.stdin.read().split()
    
n = int(input_data[0])
m = int(input_data[1])

graph = []
for i in range(n+1):
    graph.append([])
idx = 2
for i in range(m):
    u = int(input_data[idx])
    v = int(input_data[idx + 1])
    graph[u].append(v)
    graph[v].append(u)
    idx += 2
    
visited = [False] * (n + 1)
parent = [0] * (n + 1)

cycle_start = -1
cycle_end = -1
for i in range(1, n + 1):
    if visited[i]:
        continue
    stack = [(i, 0)]
    found_cycle = False
    
    while stack:
        curr, p = stack.pop()
        if visited[curr]:
            continue
            
        visited[curr] = True
        parent[curr] = p
        
        for neighbor in graph[curr]:
            if neighbor == p:
                continue
                
            if visited[neighbor]:
                cycle_start = neighbor
                cycle_end = curr
                found_cycle = True
                break
            else:
                stack.append((neighbor, curr))
        if found_cycle:
            break
    if found_cycle:
        break

if cycle_start == -1:
    print("IMPOSSIBLE")
else:
    path = []
    curr = cycle_end

    while curr != cycle_start:
        path.append(curr)
        curr = parent[curr]
    path.append(cycle_start)
    path.reverse()
    path.append(cycle_start)
    print(len(path))
    print(*(path))