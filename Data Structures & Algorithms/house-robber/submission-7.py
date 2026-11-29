class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        bottom up with optimize?

        how bottom up decision tree looks like:
        [2,9,8,3,6] -> 16
        2 -> 9 because 9 is better. The n
        left is basically just grabbing the last number
        right is appending, we choose max()
        -> max(last num, adding)
                        2 
                9               2+8
            8
                            
        '''
        if len(nums) == 1:
            return nums[0]
        prev, curr = nums[0], max(nums[0], nums[1])
        for i in range(2, len(nums)):
            tmp = curr
            curr = max(curr, prev + nums[i])
            prev = tmp

        return curr

