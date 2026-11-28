class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        '''
        len(values) = 3

        brute force (backtracking) : high time complexity (2^(m*n))
        '''
        INF = 2147483647
        # add into queue
        q = deque()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    q.append((r,c))

        # multi source bfs
        directions = ((1,0), (0,1), (-1, 0), (0,-1))
        level = 1

        while q:
            for _ in range(len(q)):
                node = q.popleft()
                r,c = node
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if(nr >= 0 and nr < len(grid) and nc >= 0 and nc < len(grid[0]) and grid[nr][nc] == INF):
                        grid[nr][nc] = min(grid[nr][nc], level)
                        q.append((nr,nc))
                    else:
                        continue
            level += 1
                        
