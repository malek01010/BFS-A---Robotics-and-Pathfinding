from collections import deque
import heapq

start = (0, 0)
goal = (4, 4)

ROWS = 5
COLS = 5

obstacles = {(1, 1), (2, 3), (3, 1)}
moves = [(1,0), (-1,0), (0,1), (0,-1)]

def bfs():
    q = deque([start])
    visited = {start}
    dist = {start: 0}

    while q:
        cur = q.popleft()

        if cur == goal:
            print("BFS reached the goal")
            print("Steps:", dist[cur])
            return

        x, y = cur
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            nxt = (nx, ny)

            if 0 <= nx < ROWS and 0 <= ny < COLS:
                if nxt not in obstacles and nxt not in visited:
                    visited.add(nxt)
                    dist[nxt] = dist[cur] + 1
                    q.append(nxt)

    print("BFS failed")

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar():
    pq = [(0, start)]
    cost = {start: 0}

    while pq:
        _, cur = heapq.heappop(pq)

        if cur == goal:
            print("A* reached the goal")
            print("Steps:", cost[cur])
            return

        x, y = cur
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            nxt = (nx, ny)

            if 0 <= nx < ROWS and 0 <= ny < COLS:
                if nxt not in obstacles:
                    new_cost = cost[cur] + 1
                    if nxt not in cost or new_cost < cost[nxt]:
                        cost[nxt] = new_cost
                        heapq.heappush(pq, (new_cost + heuristic(nxt, goal), nxt))

    print("A* failed")

print("Running BFS...")
bfs()

print("Running A*...")
astar()
