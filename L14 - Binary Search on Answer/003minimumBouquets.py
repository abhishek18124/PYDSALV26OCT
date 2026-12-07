# https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/
class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        def f(bloomDay: list[int], m: int, k: int, mid: int) -> bool:
            # check if we can make 'm' bouquets of 'k' adj flowers in 'mid' no. of days
            cnt = 0  # to track no. of adjacent bloomed flowers we've picked

            for day in bloomDay:
                if day <= mid:
                    # current flower has bloomed
                    cnt += 1
                    if cnt == k:
                        m -= 1
                        if m == 0:
                            return True
                        cnt = 0
                else:
                    # current flower has not bloomed
                    cnt = 0

            return False

        lo = min(bloomDay)
        hi = max(bloomDay)
        ans = -1

        while lo <= hi:  # time : O(log(hi-lo) * n) # space : O(1)
            mid = (lo + hi) // 2
            # can I make 'm' bouquets of 'k' adjacent flowers in 'mid' days ?
            if f(bloomDay, m, k, mid):
                ans = mid
                hi = mid - 1
            else:
                lo = mid + 1

        return ans
