class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        def backtrack(i,subset):
            # base case, out of index
            if i > len(nums):
                return []
            else:
                res.append(subset[:])
            # exploration
                # add 
                # remove 
            for index in range(i, len(nums)):
                if index > i and nums[index] == nums[index-1]:
                    continue

                subset.append(nums[index])
                backtrack(index+1, subset)
                subset.pop()

        backtrack(0, [])

        return res