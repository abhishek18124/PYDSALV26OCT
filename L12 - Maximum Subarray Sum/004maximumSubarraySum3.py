# time : O(n)
# space: O(n) due to x[]
def maximum_subarray_sum(arr: list[int], n: int) -> int:
    x = [None] * n
    x[0] = arr[0]
    max_so_far = x[0]

    for i in range(1, n):
        x[i] = max(x[i - 1] + arr[i], arr[i])
        max_so_far = max(max_so_far, x[i])

    return max_so_far


n = int(input())
arr = list(map(int, input().split()))

print(maximum_subarray_sum(arr, n))
