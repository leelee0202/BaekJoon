H, M = map(int, input().split())
X = int(input())

total = (H*60) + M + X
total = total % 1440
H = total / 60
M = total % 60
print(int(H), M)

"""
상태 : H, M, X, total 필요
업데이트 : total = 60*H + M + X, total = total % 1440
반복 : 필요 x
출력 : H = total // 60, M = total % 60   
"""
