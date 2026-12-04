# time : O(n)
# space: O(1)
def target_sum_pairs(arr: list[int], n: int, t: int) -> int:
    cnt = 0  # to track no. of valid pairs in arr[]

    i, j = 0, n - 1

    while i < j:
        pair_sum = arr[i] + arr[j]
        if pair_sum == t:
            cnt += 1
            i += 1
            j -= 1
        elif pair_sum > t:
            j -= 1
        else:
            # pair_sum < t
            i += 1

    return cnt


n = int(input())
arr = list(map(int, input().split()))
t = int(input())

print(target_sum_pairs(arr, n, t))
