class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(set)
        in_degress = defaultdict(int)

        for u, v in edges:
            adj[u].add(v)
            in_degress[v] += 1

        visited = set()
        result = []

        def top_sort(node, path):
            if node in path:
                raise Exception("Cycle!")
            if node in visited:
                return
            
            visited.add(node)
            path.add(node)

            for neighbour in adj[node]:
                top_sort(neighbour, path)

            path.remove(node)
            result.append(node)

        for i in range(n):
            top_sort(i, set())
        
        
        def only_zero_indegress(node: int) -> bool:
            for i in range(n):
                if i == node: continue
                if in_degress[i] == 0: return False
            return True

        if in_degress[result[-1]] == 0 and \
            only_zero_indegress(result[-1]):
            return result[-1]
        return -1

