class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26

        current = 0
        total = 0

        for i in range(len(s)):
            x = ord(s[i]) - ord('a')

            current += i - last[x]

            last[x] = i

            total += current

        return total