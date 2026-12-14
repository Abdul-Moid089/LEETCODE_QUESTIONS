class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]
        for u, v, w in times:
            adj[u].append((v, w))
            
        dist = [float('inf')] * (n + 1)
        
        def dfs(node, time):
            if time >= dist[node]:
                return
            dist[node] = time
            for ngh, w in sorted(adj[node], key=lambda x: x[1]):
                dfs(ngh, time + w)
                
        dfs(k, 0)
        ans = max(dist[1:])
        return ans if ans != float('inf') else -1