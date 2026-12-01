# time : O(n^3)
# space: O(1)


def generate_subarray(arr: list[int], n: int) -> None:
    for i in range(n):  # i lies in [0, n) i.e. [0, n-1]
        for j in range(i, n):  # j lies in [i, n) i.e. [i, n-1]
            # print the subarray that starts at the ith
            # index and ends at the jth index

            # print(*arr[i : j + 1])

            for k in range(i, j + 1):  # k lies in [i, j+1) i.e. [i, j]
                print(arr[k], end=" ")

            print()

        print()


n = int(input())
arr = list(map(int, input().split()))

generate_subarray(arr, n)
