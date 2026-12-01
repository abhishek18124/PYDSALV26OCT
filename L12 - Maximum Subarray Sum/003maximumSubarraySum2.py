def maximum_subarray_sum(arr: list[int], n: int, p_sum: list[int]) -> int:
    max_so_far = float("-inf")  # tracks the maximum subarray sum

    for i in range(n):
        for j in range(i, n):
            # find the sum of the subarray that starts
            # at the ith index and ends at the jth index

            # if i == 0:
            #     s = p_sum[j]
            # else:
            #     s = p_sum[j] - p_sum[i - 1]

            s = p_sum[j] if i == 0 else p_sum[j] - p_sum[i - 1]

            max_so_far = max(max_so_far, s)

    return max_so_far


n = int(input())
arr = list(map(int, input().split()))

# time : O(n)
# space: O(n) due to p_sum[]

p_sum = [None] * n
p_sum[0] = arr[0]

for i in range(1, n):
    p_sum[i] = p_sum[i - 1] + arr[i]

print(maximum_subarray_sum(arr, n, p_sum))

# total time : n + n^2 ~ O(n^2)
# total space: n ~ O(n) due to p_sum[]
