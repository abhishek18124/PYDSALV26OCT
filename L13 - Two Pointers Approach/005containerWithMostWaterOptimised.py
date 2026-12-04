class Solution:
    # time : O(n)
    # space: O(1)
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        max_so_far = 0

        i, j = 0, n - 1

        while i < j:
            # find the area of the container formed using
            # the ith and the jth line

            w = j - i
            h = min(height[i], height[j])
            a = w * h

            max_so_far = max(max_so_far, a)

            if height[i] < height[j]:
                i += 1
            else:
                j -= 1

        return max_so_far
