# time : O(n^2)
def generate_pairs(arr: list[int], n: int) -> None:
    for i in range(n - 1):  # [0, n-1) i.e. [0, n-2]
        for j in range(i + 1, n):  # [i+1, n) i.e. [i+1, n-1]
            print(arr[i], arr[j])
        print()


n = int(input())
arr = list(map(int, input().split()))

generate_pairs(arr, n)
