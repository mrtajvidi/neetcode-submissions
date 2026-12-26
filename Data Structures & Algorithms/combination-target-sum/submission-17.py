class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()

        def dfs(i, subset, subtotal):
           
            if subtotal == target:
                res.append(subset.copy())
                return
            
            for j in range(i, len(nums)):

                if subtotal + nums[j] > target: 
                    return

                subset.append(nums[j])                
                dfs(j, subset, subtotal + nums[j])                
                subset.pop()                
            
        dfs(0, [], 0)
        return res

            