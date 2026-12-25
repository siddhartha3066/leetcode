class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1

        n = min(n, 6)
        seen = set()
        for mask in range(16):
            count = bin(mask).count('1')
            if count <= presses and (presses - count) % 2 == 0:
                bulbs = []
                for i in range(1, n + 1):
                    bulb = 1
                    if mask & 1:
                        bulb ^= 1

                    if mask & 2 and i % 2 == 0:
                        bulb ^= 1

                    if mask & 4 and i % 2 == 1:
                        bulb ^= 1

                    if mask & 8 and i % 3 == 1:
                        bulb ^= 1

                    bulbs.append(bulb)
                seen.add(tuple(bulbs))

        return len(seen)
