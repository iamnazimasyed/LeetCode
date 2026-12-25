class Solution:
    def checkPerfectNumber(self, n: int) -> bool:
        if n <= 1:
            return False
        else:
            c_o = 0
            c = 0
            for i in range(1,int(n**0.5)+1):
                if n % i == 0:
                    c = c + i
                    others = n//i
                    if others != i and n != others:
                        c_o = c_o + others
            a = c_o + c
            if a == n:
                return True
            else:
                return False
