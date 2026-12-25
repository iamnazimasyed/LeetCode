class Solution:
    def checkPerfectNumber(self, n: int) -> bool:
        if n <= 1 or n % 2 != 0:
            return False
        else:
            c = 0
            for i in range(1,int(n**0.5)+1):
                if n % i == 0:
                    c = c + i
                    if n//i != i and n//i != n:
                        c  = c + n//i
            return c == n