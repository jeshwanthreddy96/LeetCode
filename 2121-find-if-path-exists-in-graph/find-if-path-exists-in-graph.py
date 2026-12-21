class Solution(object):
    def validPath(self, n, edges, source, destination):
        if source == destination:
            return True

        adj = {i: [] for i in range(n)}

        for s, d in edges:
            adj[s].append(d)
            adj[d].append(s)

        q = [source]
        visited = {source}

        while q:
            curr = q.pop(0)  
            for nei in adj[curr]: 
                if nei == destination:
                    return True
                if nei not in visited:
                    q.append(nei)    
                    visited.add(nei)
        return False