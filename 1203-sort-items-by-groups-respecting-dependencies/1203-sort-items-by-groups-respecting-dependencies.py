
class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topological_sort(graph, indegree):
            from collections import deque

            queue = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return result if len(result) == len(indegree) else []

        sorted_groups = topological_sort(group_graph, group_indegree)

        if not sorted_groups:
            return []

        sorted_items = topological_sort(item_graph, item_indegree)

        if not sorted_items:
            return []

        group_items = [[] for _ in range(m)]

        for item in sorted_items:
            group_items[group[item]].append(item)

        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer
