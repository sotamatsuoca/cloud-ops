class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        components = {}
        for i in range(n):
            components.setdefault(find(i), []).append(i)

        result = [''] * n
        for indices in components.values():
            chars = sorted(s[i] for i in indices)
            for i, c in zip(indices, chars):
                result[i] = c
        return ''.join(result)