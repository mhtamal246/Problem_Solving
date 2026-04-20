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

parent = [0] * (n + 1) 
queue = deque([1])
visited[1] = True

while queue:
    curr = queue.popleft()
    if curr == n:
        break
    for neighbor in graph[curr]:
        if not visited[neighbor]:
            visited[neighbor] = True
            parent[neighbor] = curr
            queue.append(neighbor)
            
if not visited[n]:
    print("IMPOSSIBLE")
    exit()
    
path = []
curr = n
while curr != 0:
    path.append(curr)
    curr = parent[curr]
path.reverse()
print(len(path))
print(*(path))