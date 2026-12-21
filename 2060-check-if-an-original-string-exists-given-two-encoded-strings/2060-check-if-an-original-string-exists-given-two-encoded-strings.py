
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:

        n = len(s1)
        m = len(s2)

        memo = {}

        def dfs(i, j, diff):

            if (i, j, diff) in memo:
                return memo[(i, j, diff)]

            if i == n and j == m:
                return diff == 0

            # Process digits in s1
            if i < n and s1[i].isdigit():

                num = 0
                k = i

                while k < n and s1[k].isdigit():

                    num = num * 10 + int(s1[k])
                    k += 1

                    if dfs(k, j, diff + num):
                        memo[(i, j, diff)] = True
                        return True

            # Process digits in s2
            if j < m and s2[j].isdigit():

                num = 0
                k = j

                while k < m and s2[k].isdigit():

                    num = num * 10 + int(s2[k])
                    k += 1

                    if dfs(i, k, diff - num):
                        memo[(i, j, diff)] = True
                        return True

            # Extra characters from s1
            if diff > 0:

                if j < m and s2[j].isalpha():

                    if dfs(i, j + 1, diff - 1):
                        memo[(i, j, diff)] = True
                        return True

            # Extra characters from s2
            elif diff < 0:

                if i < n and s1[i].isalpha():

                    if dfs(i + 1, j, diff + 1):
                        memo[(i, j, diff)] = True
                        return True

            # Both characters must match
            else:

                if i < n and j < m:

                    if s1[i].isalpha() and s2[j].isalpha():

                        if s1[i] == s2[j]:

                            if dfs(i + 1, j + 1, 0):
                                memo[(i, j, diff)] = True
                                return True

            memo[(i, j, diff)] = False
            return False

        return dfs(0, 0, 0)
