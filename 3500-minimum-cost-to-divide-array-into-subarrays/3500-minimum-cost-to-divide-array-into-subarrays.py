
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        p = [0] * (n + 1)
        c = [0] * (n + 1)

        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        INF = float('inf')

        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for t in range(1, n + 1):
            curr = [INF] * (n + 1)
            lines = []
            head = 0

            def add(m, b):
                while len(lines) - head >= 2:
                    m1, b1 = lines[-2]
                    m2, b2 = lines[-1]

                    if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                        lines.pop()
                    else:
                        break

                lines.append((m, b))

            def query(x):
                nonlocal head

                while head + 1 < len(lines):
                    m1, b1 = lines[head]
                    m2, b2 = lines[head + 1]

                    if m1 * x + b1 >= m2 * x + b2:
                        head += 1
                    else:
                        break

                m, b = lines[head]
                return m * x + b

            for i in range(t, n + 1):
                j = i - 1

                if prev[j] != INF:
                    add(-c[j], prev[j])

                x = p[i] + k * t

                curr[i] = x * c[i] + query(x)

            ans = min(ans, curr[n])
            prev = curr

        return ans
