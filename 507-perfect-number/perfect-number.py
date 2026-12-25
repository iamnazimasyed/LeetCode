import math

class Solution:
    def checkPerfectNumber(self, n: int) -> bool:
        if n <= 1 or n % 2 != 0:
            return False
        c = 1
        for i in range(2, math.isqrt(n) + 1):
            if n % i == 0:
                c += i
                other = n // i
                if other != i:
                    c += other
        return c == n