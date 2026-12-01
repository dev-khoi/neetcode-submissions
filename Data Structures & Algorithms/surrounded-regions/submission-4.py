class Solution:
    def solve(self, board: List[List[str]]) -> None:
        '''
        we are given a board full of x's and o's
        mission: find all the enclosed o's and replace with x
        enclosed meaning: not a part touching the edge

        how to do this: 
        1. find all the coord's of need to replace coord
        2. replace

        1: finding:
            result = (exploration 4 ways combined)
                the exploration will return false if touching edge
                it will explore more if it's another O
        '''
        ROWS, COLS = len(board), len(board[0])
        # path can be the place where we will perform the replacemnt of o -> x
        path = set()
        # find all the coords that are not surrounded by traversal from 4 sides up 
        # mark it and turn the rest to m*n
        # supposed the passed (r,c) are 'O'
        def dfs(r, c):
            # base case: meanig its not valid: it is out of grid, or it is O
            if r not in range(ROWS) or c not in range(COLS) or board[r][c] != 'O' or (r,c) in path:
                return
            # calculation of valid state, add into array to not remove it
            path.add((r,c)) 
            # exploration
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r, c+1)
            dfs(r, c-1)
        
        # traversal from 4 sides
        # TRAVERSAL FROM LEFT, RIGHT
        for r in range(ROWS):
            for c in (0, COLS -1):
                if board[r][c] == 'O' and (r,c) not in path:
                    dfs(r,c)

        # TRAVERSAL FROM TOP TO BOTTOM
        for r in (0, ROWS -1):
            for c in range(COLS):
                if board[r][c] == 'O' and (r,c) not in path:
                    dfs(r,c)



        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in path:
                    continue
                # replace
                elif board[r][c] == 'O':
                    board[r][c] = 'X' 
'''
WHAT IS SEARCH, PERFECT, UNDERSTAND THE SPECIFIC KEYWORD: EG,. PERFECT BINARY TREE
all the definitions of all the concepts

'''
        