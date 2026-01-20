class Solution:
    def numberOfChild(self, n: int, k: int) -> int:
        period = 2 * (n - 1)
        k = k % period
        if k < n:
            return k
        else:
            return period - k