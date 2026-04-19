import sys
from collections import deque
input_data = sys.stdin.read().split()
n = int(input_data[0])
m = int(input_data[1])

grid = []
for i in range(2, n+2):
    grid.append(list(input_data[i]))
room_count = 0

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

for r in range(n):
    for c in range(m):
        if grid[r][c] == '.':
            room_count += 1
            queue = deque([(r, c)])
            grid[r][c] = '#'
            
            while queue:
                curr_r, curr_c = queue.popleft()
                for i in range(4):
                    new_r = curr_r + dr[i]
                    new_c = curr_c + dc[i]
                    
                    if (0 <= new_r < n and 
                        0 <= new_c < m and grid[new_r][new_c] == '.'):
                        grid[new_r][new_c] = '#' 
                        queue.append((new_r, new_c))
                        
print(room_count)
