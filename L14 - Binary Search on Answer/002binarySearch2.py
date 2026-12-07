# time : O(logn)
# space: O(1)
def binary_search(arr: list[int], n: int, t: int) -> int:
    lo, hi = 0, n - 1
    ans = -1

    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == t:
            # target is found at index mid
            ans = mid
            hi = mid - 1
        elif t > arr[mid]:
            # go towards the right of mid to search for the target
            # reduce the search space from [lo, hi] to [mid+1, hi]
            lo = mid + 1
        else:
            # t < arr[mid]
            # go towards the left of mid to search for the target
            # reduce the search space [lo, hi] to [lo, mid-1]
            hi = mid - 1

    return ans


n = int(input())
arr = list(map(int, input().split()))
t = int(input())

print(binary_search(arr, n, t))
