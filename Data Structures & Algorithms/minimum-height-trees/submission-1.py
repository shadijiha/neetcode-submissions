class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n <= 2:
            return [i for i in range(n)]

        adj = defaultdict(set)
        for a, b in edges:
            adj[a].add(b)
            adj[b].add(a)
        
        adj = dict(adj) # freeze the dict

        leaves = deque([x for x in range(n) if (adj[x] and len(adj[x]) == 1)])
        remaining_nodes = n

        while remaining_nodes > 2:
            count = len(leaves)
            remaining_nodes -= count

            for _ in range(count):
                leaf = leaves.popleft()
                neighbour = adj[leaf].pop()
                del adj[leaf]

                # remove the leaf from the neighbour
                adj[neighbour].remove(leaf)

                # if it is only 1 indegree then it is a leaf
                if len(adj[neighbour]) == 1:
                    leaves.append(neighbour)
        
        return list(leaves)
                
