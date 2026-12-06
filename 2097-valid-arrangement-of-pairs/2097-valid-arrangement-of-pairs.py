class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = {}
        in_deg = {}
        out_deg = {}

        for u, v in pairs:
            if u not in adj:
                adj[u] = []
            if u not in out_deg:
                out_deg[u] = 0
            if u not in in_deg:
                in_deg[u] = 0

            if v not in adj:
                adj[v] = []
            if v not in out_deg:
                out_deg[v] = 0
            if v not in in_deg:
                in_deg[v] = 0

            adj[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1

        start_node = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start_node = node
                break

        path = []
        st = [start_node]

        while st:
            curr = st[-1]
            if adj[curr]:
                nxt = adj[curr].pop()
                st.append(nxt)
            else:
                path.append(st.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]