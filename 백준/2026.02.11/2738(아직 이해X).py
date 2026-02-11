n, m = map(int, input().split())

A = [list(map(int, input().split())) for _ in range(n)]

for i in range(n):
    B = list(map(int, input().split()))
    print(*[A[i][j] + B[j] for j in range(m)])
