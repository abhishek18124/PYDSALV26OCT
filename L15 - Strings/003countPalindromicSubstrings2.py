# time : O(n^3)
# space: O(1)


def count_palindromic_substrings(s: str) -> int:
    def is_palindrome(i: int, j: int) -> bool:
        while i < j:
            if s[i] == s[j]:
                i += 1
                j -= 1
            else:
                # s is not a palindrome
                return False

        # s is a palindrome
        return True

    cnt = 0  # tracks the count of palindromic substrings in s

    n = len(s)
    for i in range(n):
        for j in range(i, n):
            # check if the s[i...j] is a palindrome or not
            if is_palindrome(i, j):
                cnt += 1

    return cnt


s = input()
print(count_palindromic_substrings(s))
