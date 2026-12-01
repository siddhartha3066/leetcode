class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        
        def lcm(x, y):
            return (x * y) // math.gcd(x, y)

        import math

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)

        abc = lcm(ab, c)

        left = 1
        right = 2 * 10**9

        while left < right:
            mid = (left + right) // 2

            count = (mid // a) + (mid // b) + (mid // c)
            count -= (mid // ab) + (mid // bc) + (mid // ac)
            count += mid // abc

            if count >= n:
                right = mid
            else:
                left = mid + 1

        return left
