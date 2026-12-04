class Solution:
    # time : O(n^2) => TLE since n <= 10^5
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        max_so_far = 0

        for i in range(n):
            for j in range(i + 1, n):
                # compute the area of the container
                # formed using the ith and jth line
                w = j - i
                h = min(height[i], height[j])
                a = w * h
                max_so_far = max(max_so_far, a)

        return max_so_far
