# time : O(n^2)
# space: O(1)
def target_sum_pairs(arr: list[int], n: int, t: int) -> int:
    cnt = 0  # to track no. of valid pairs in arr[]

    for i in range(n - 1):  # [0, n-1) i.e. [0, n-2]
        for j in range(i + 1, n):  # [i+1, n) i.e. [i+1, n-1]
            pair_sum = arr[i] + arr[j]
            if pair_sum == t:
                # print(arr[i], arr[j])
                cnt += 1

    return cnt


n = int(input())
arr = list(map(int, input().split()))
t = int(input())

print(target_sum_pairs(arr, n, t))
