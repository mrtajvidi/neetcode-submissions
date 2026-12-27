class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        res = []
        pick = [False] * len(nums)
        perm = []

        def backtrack():
            if len(perm) == len(nums):
                res.append(perm.copy())
                return 
            
            for i in range(len(nums)):
                if pick[i]: 
                    continue

                if i and nums[i] == nums[i - 1] and not pick[i - 1]:
                    continue

                pick[i] = True
                perm.append(nums[i])
                backtrack()
                perm.pop()
                pick[i] = False
        
        backtrack()
        return res
            
            