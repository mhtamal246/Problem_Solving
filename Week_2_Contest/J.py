import sys
input = sys.stdin.readline

def c_fact(n, f):
    count = 0
    power = f
    while power <= n:
        count += n // power
        power *= f
    return count

def c_num(n, f):
    count = 0
    while n % f == 0:
        count += 1
        n //= f
    return count

T = int(input())
for case in range(1, T + 1):
    n, r, p, q = map(int, input().split())

    twos = c_fact(n, 2) - c_fact(r, 2) - c_fact(n - r, 2)
    fives = c_fact(n, 5) - c_fact(r, 5) - c_fact(n - r, 5)

    twos += q * c_num(p, 2)
    fives += q * c_num(p, 5)

    print(f"Case {case}: {min(twos, fives)}")
