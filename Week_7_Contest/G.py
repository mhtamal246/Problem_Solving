import sys
from collections import deque

input_data = sys.stdin.read().split()  
n = int(input_data[0])
m = int(input_data[1])

grid = []
start_r = start_c = end_r = end_c = -1

for i in range(n):
    row = list(input_data[2 + i])
    grid.append(row)
    for j in range(m):
        if row[j] == 'A':
            start_r, start_c = i, j
        elif row[j] == 'B':
            end_r, end_c = i, j

moves = [[''] * m for _ in range(n)]
queue = deque([(start_r, start_c)])

grid[start_r][start_c] = '#'

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]
dir_chars = ['U', 'D', 'L', 'R']

reached_end = False

while queue and not reached_end:
    curr_r, curr_c = queue.popleft()

    for i in range(4):
        new_r = curr_r + dr[i]
        new_c = curr_c + dc[i]

        if 0 <= new_r < n and 0 <= new_c < m and grid[new_r][new_c] != '#':

            moves[new_r][new_c] = dir_chars[i]

            if new_r == end_r and new_c == end_c:
                reached_end = True
                break

            grid[new_r][new_c] = '#'
            queue.append((new_r, new_c))

if not reached_end:
    print("NO")
    exit()
    
print("YES")

reverse_math = {
    'U': (1, 0),
    'D': (-1, 0),
    'L': (0, 1),
    'R': (0, -1)
}

path = []
curr_r, curr_c = end_r, end_c

while curr_r != start_r or curr_c != start_c:

    last_move = moves[curr_r][curr_c]
    path.append(last_move)
    
    rev_r, rev_c = reverse_math[last_move]
    curr_r += rev_r
    curr_c += rev_c
    
path.reverse()

print(len(path))
print("".join(path))