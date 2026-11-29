
class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:

        parent = [i for i in range(n)]

        # Find the parent of a person
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        result = []

        # Process every friend request
        for u, v in requests:

            pu = find(u)
            pv = find(v)

            # Already in the same group
            if pu == pv:
                result.append(True)
                continue

            # Check all restrictions
            can_be_friends = True

            for x, y in restrictions:
                px = find(x)
                py = find(y)

                if (pu == px and pv == py) or (pu == py and pv == px):
                    can_be_friends = False
                    break

            # If no restriction is violated, merge groups
            if can_be_friends:
                parent[pu] = pv
                result.append(True)
            else:
                result.append(False)

        return result
