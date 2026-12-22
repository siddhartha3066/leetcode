class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        counts = sorted(freq.values())

        ans = 0

        while len(counts) > k:
            ans += counts.pop(0)

        return ans