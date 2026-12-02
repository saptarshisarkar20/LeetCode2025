class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(i: int) -> int:
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]

        def union(i: int, j: int) -> None:
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        # 1. Group connected indices together
        for u, v in pairs:
            union(u, v)

        # 2. Collect indices and characters for each connected component
        components = defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)

        # 3. Sort characters within each component and rebuild the string
        res = list(s)
        for indices in components.values():
            chars = sorted(res[i] for i in indices)
            for idx, char in zip(indices, chars):
                res[idx] = char

        return "".join(res)