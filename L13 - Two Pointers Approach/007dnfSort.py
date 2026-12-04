class Solution:
    # time : O(n)
    # space: O(1)
    def sortColors(self, arr: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(arr)
        low, mid, high = 0, 0, n - 1
        # arr[0...low-1] => zeros
        # arr[low...mid-1] => ones
        # arr[mid...high] => unknown
        # arr[high+1...n-1] => twos

        while mid <= high:
            if arr[mid] == 0:
                arr[mid], arr[low] = arr[low], arr[mid]
                low += 1
                mid += 1
            elif arr[mid] == 1:
                mid += 1
            elif arr[mid] == 2:
                arr[mid], arr[high] = arr[high], arr[mid]
                high -= 1

        print(arr)
