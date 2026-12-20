# 정육면체의 각 모서리를 n등분한 격자점 두 개를 이은 선분 중에서
# 그 선분을 한 변으로 하는 정육면체의 부피가 2에 가장 가까운 것을 찾는다.

LAST = 60                                 # 1부터 몇까지 계산할지

for n in list(range(1, LAST + 1)) + [100]:
    best_error = 100                      # 지금까지 찾은 가장 작은 차이
    for a in range(1, n + 1):             # 가로 방향 칸 수
        for b in range(0, a + 1):         # 세로 방향 칸 수 (a 이하만 보면 충분)
            for c in range(0, b + 1):     # 높이 방향 칸 수 (b 이하만 보면 충분)
                d = (a*a + b*b + c*c) ** 0.5 / n   # 선분의 길이
                volume = d ** 3                    # 정육면체의 부피
                error = abs(volume - 2)            # 2와의 차이
                if error < best_error:
                    best_error = error
                    answer = (a, b, c, d, volume)
    a, b, c, d, volume = answer
    print(n, a, b, c, f"{d:.6f}", f"{volume:.6f}", f"{best_error:.6f}")
