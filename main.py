from collections import deque

def solve(graph, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        node = q.popleft()
        for nei in graph[node]:
            if nei not in dist:
                dist[nei] = dist[node] + 1
                q.append(nei)
    return dist

graph = {
    0: [1,2],
    1: [0,3],
    2: [0,3],
    3: [1,2]
}

print(solve(graph, 0))
