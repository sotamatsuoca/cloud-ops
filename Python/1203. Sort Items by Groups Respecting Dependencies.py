class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        group = group[:]
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_graph = [[] for _ in range(m)]
        group_indeg = [0] * m

        for i in range(n):
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    item_graph[j].append(i)
                    item_indeg[i] += 1
                else:
                    group_graph[group[j]].append(group[i])
                    group_indeg[group[i]] += 1

        def topo(nodes, graph, indeg):
            queue = [v for v in nodes if indeg[v] == 0]
            order = []
            idx = 0
            while idx < len(queue):
                v = queue[idx]
                idx += 1
                order.append(v)
                for w in graph[v]:
                    indeg[w] -= 1
                    if indeg[w] == 0:
                        queue.append(w)
            return order if len(order) == len(nodes) else []

        group_order = topo(list(range(m)), group_graph, group_indeg)
        if not group_order:
            return []

        members = [[] for _ in range(m)]
        for i in range(n):
            members[group[i]].append(i)

        result = []
        for g in group_order:
            order = topo(members[g], item_graph, item_indeg)
            if len(order) != len(members[g]):
                return []
            result.extend(order)
        return result