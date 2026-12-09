def f(arr: list[int], n: int, k: int, mid: int) -> bool:
    cnt = 0
    for rope_len in arr:
        cnt += rope_len // mid

    return cnt >= k


n, k = map(int, input().split())
arr = [int(input()) for _ in range(n)]
lo, hi = 0, 1e7
ans = 0

# time : O(50 * n )

for _ in range(50):
    mid = (lo + hi) / 2
    # check if we can cut >= k pieces of len mid
    if f(arr, n, k, mid):
        ans = mid
        lo = mid
    else:
        hi = mid

# print(ans)

print(f"{ans:.7f}")
print(f"{lo:.7f}")
