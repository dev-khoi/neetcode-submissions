class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        bottom up solution:
        base case: starting from subproblem
        ''' 
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]
        # init the table
        cache = [0] * len(nums)
        # assigne edge cases
        # 0 and 1 base case because you can either start from 2 or 9 and keep going
        cache[0], cache[1] = nums[0], max(nums[0], nums[1])

        # compute each step and assign
        for i in range(2, len(nums)):
            cache[i] = max(cache[i - 1], nums[i] + cache[i - 2])

        return cache[-1]
