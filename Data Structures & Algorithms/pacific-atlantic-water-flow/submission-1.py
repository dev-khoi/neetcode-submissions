class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        '''
        problems: tring to find mutual cells flowing to both oceans
        The main problem to understand is that: we can reverse the logic, by building the result from finding which cells both ocean are filled to. So 2 passes to find the mutual cells
        '''
        path = set()
        ROWS, COLS = len(heights), len(heights[0])
        mutual = [[0] * COLS for _ in range(ROWS)]
        result = []
        # index 0 is spacific, index 1 is atlantic
        def dfs(r,c, lastVal, isSpacific):
            # condition 
            # BASE CASE
            if not (c in range(COLS)) or  not (r in range(ROWS)) or (r,c) in path:
                return
            # CALCULATION
            if heights[r][c] < lastVal:
                return

            if isSpacific: 
                mutual[r][c] = 1
            else:
                # add to res since both are valid
                if mutual[r][c] == 1:
                    mutual[r][c] = 2
                    result.append([r,c])

            path.add((r,c))
            # EXPLORATION
            dfs(r+1, c, heights[r][c], isSpacific)
            dfs(r-1, c, heights[r][c], isSpacific)
            dfs(r, c+1, heights[r][c], isSpacific)
            dfs(r, c-1, heights[r][c], isSpacific)
        # from both seas traversal
        # PASS 1: Pacific
        for r in range(ROWS):
            dfs(r, 0, heights[r][0], True)

        for c in range(COLS):
            dfs(0, c, heights[0][c], True)

        # Reset visited cells
        path.clear()

        # PASS 2: Atlantic
        for r in range(ROWS):
            dfs(r, COLS - 1, heights[r][COLS - 1], False)

        for c in range(COLS):
            dfs(ROWS - 1, c, heights[ROWS - 1][c], False)
        return result