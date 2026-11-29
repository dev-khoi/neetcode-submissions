class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        approach: using top down
        main edge case: either start or last (choosing none could belong to either case)
        return max(the first house included, the last house included)
        '''
        if len(nums) == 1:
            return nums[0]

        # first col: taking last house
        # last col: taking first house
        cache = [[-1] * 2 for _ in range(len(nums))]

        # flag in this context means that take first house but not the seconds house 
        # True -> first house
        def dfs(i,flag):
            # base case, index + flag check (first house accessed and last index access)
            if i >= len(nums) or (flag == True and i == len(nums) - 1):
                return 0
            # memorization check
            if cache[i][flag] != -1:
                return cache[i][flag]
            # calculation
            cache[i][flag] = max(dfs(i+1,flag), nums[i] + dfs(i+2, flag))
            # return the result
            return cache[i][flag]
        return max(dfs(0, True), dfs(1, False))