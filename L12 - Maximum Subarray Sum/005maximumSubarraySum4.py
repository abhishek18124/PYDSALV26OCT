# time : O(n)
# space: O(1)
def maximum_subarray_sum(arr: list[int], n: int) -> int:
    x = arr[0]  # x represents x[0]
    max_so_far = x

    for i in range(1, n):
        x = max(x + arr[i], arr[i])
        max_so_far = max(max_so_far, x)

    return max_so_far


n = int(input())
arr = list(map(int, input().split()))

print(maximum_subarray_sum(arr, n))
