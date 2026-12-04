import heapq

class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:
        if not heightMap or not heightMap[0]:
            return 0
            
        m, n = len(heightMap), len(heightMap[0])
        visited = [[False] * n for _ in range(m)]
        heap = []
        
        # 1. Push all boundary cells into the min-heap and mark them visited
        for i in range(m):
            for j in range(n):
                if i == 0 or i == m - 1 or j == 0 or j == n - 1:
                    heapq.heappush(heap, (heightMap[i][j], i, j))
                    visited[i][j] = True
                    
        water = 0
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        # 2. Process cells from the lowest boundary inward
        while heap:
            h, r, c = heapq.heappop(heap)
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    # If neighbor is lower than current boundary height, it traps water
                    water += max(0, h - heightMap[nr][nc])
                    # Push the max of current height and neighbor height into heap
                    heapq.heappush(heap, (max(h, heightMap[nr][nc]), nr, nc))
                    
        return water