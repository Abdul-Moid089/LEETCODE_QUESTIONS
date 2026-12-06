from collections import defaultdict


class Solution:

    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)

        # Build the directed graph and track degrees
        for u, v in pairs:
            adj[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1

        # Find the starting node:
        # If an Eulerian path (not a circuit) exists, start where out_degree - in_degree == 1.
        # Otherwise (Eulerian circuit), start at any node with outgoing edges.
        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break

        # Hierholzer's algorithm (iterative DFS to avoid recursion limit on 10^5 edges)
        path = []
        stack = [start_node]

        while stack:
            curr = stack[-1]
            if adj[curr]:
                next_node = adj[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        # Reverse the post-order node path and reconstruct the pairs
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]