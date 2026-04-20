import sys
from collections import deque

input_data = sys.stdin.read().split()
    
n = int(input_data[0])
m = int(input_data[1])

graph = []
for i in range(n + 1):
    graph.append([])
idx = 2
for i in range(m):
    u = int(input_data[idx])
    v = int(input_data[idx + 1])

    graph[u].append(v)
    graph[v].append(u)
    idx += 2
    
teams = [0] * (n + 1) 
for i in range(1, n + 1):
    if teams[i] == 0:
        queue = deque([i])
        teams[i] = 1
    
        while queue:
            curr = queue.popleft()
            
            for friend in graph[curr]:
                if teams[friend] == 0:
                    if teams[curr] == 1:
                        teams[friend] = 2
                        
                    else:
                        teams[friend] = 1
                        
                    queue.append(friend)
                    
                elif teams[friend] == teams[curr]:
                    print("IMPOSSIBLE")
                    exit()

print(*(teams[1:]))
