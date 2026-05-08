import sys

data = sys.stdin.buffer.read().split()
if not data:
	sys.exit(0)

it = iter(map(int, data))
n = next(it)
m = next(it)
q = next(it)

INF = 10**18
dist = [[INF] * n for i in range(n)]
for i in range(n):
	dist[i][i] = 0

for i in range(m):
	a = next(it) - 1
	b = next(it) - 1
	c = next(it)
	if c < dist[a][b]:
		dist[a][b] = c
		dist[b][a] = c

rng = range(n)
for k in rng:
	dk = dist[k]
	for i in rng:
		di = dist[i]
		ik = di[k]
		if ik == INF:
			continue
		for j in rng:
			nd = ik + dk[j]
			if nd < di[j]:
				di[j] = nd

out = []
append = out.append
for i in range(q):
	a = next(it) - 1
	b = next(it) - 1
	d = dist[a][b]
	if d >= INF:
		append("-1")
	else:
		append(str(d))

sys.stdout.write("\n".join(out))
