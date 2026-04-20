import sys
from collections import deque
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
repr = [] 

for i in range(1, n + 1):
    if not visited[i]:
        repr.append(i)
        queue = deque([i])
        visited[i] = True
        
        while queue:
            curr = queue.popleft()
            for neighbor in graph[curr]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)
                    
num_roads = len(repr) - 1
print(num_roads)

for j in range(num_roads):
    print(f"{repr[j]} {repr[j+1]}")