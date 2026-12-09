class Solution:
    # time : O(n^2)
    # space: O(1)
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        cnt = 0  # tracks the count of palindromic substrings in s

        # 1. count the odd length palindromic substrings in s

        i = 0
        while i < n:
            # find out no. of odd length palindromic substrings with s[i] as center
            j = 0

            while i - j >= 0 and i + j < n and s[i - j] == s[i + j]:
                cnt += 1
                j += 1

            i += 1

        # 2. count the even length palindromic substrings in s

        i = 0.5
        while i < n:
            # find out no. of even length palindromic substring for the current center

            j = 0.5

            while i - j >= 0 and i + j < n and s[int(i - j)] == s[int(i + j)]:
                cnt += 1
                j += 1

            i += 1

        return cnt
