class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        A bit of revision about dynamic programming. So we have two approaches, which is top-down, bottom-up. Or bottom-up, we build by tabulations, and top-down we do recursion with memorizations. So the top dial would solve the last element in an array, first, but bottom up will solve the smaller problem starting from the start

        # finding out the most amount (2 space apart for each element)
        
        nums = [6, 9, 1,1, 6 , 9 ,3,3]

        where I'm stuck initially: can't calculate the max at that input
        # draw down decision tree if it's hard to visualize the calculation

                    2
            9           2+8
        8     9+3     2+3  2+8+6
        '''
        cache = [-1] * len(nums)
        def dfs(i): 
            # base case: out of bound, so don't register asnything
            if i >= len(nums):
                return  0

            # check the memorization
            if cache[i] != -1:
                return cache[i]
            
            # calculate the max at that input
            cache[i] = max(dfs(i+1), nums[i] + dfs(i+ 2))
            return cache[i]
            
        return         dfs(0)
