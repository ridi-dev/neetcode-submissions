class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def helper(nums, target, curr):
            if target == 0:
                res.append(curr)
                return
            if target < 0:
                return
            if not nums:
                return
            helper(nums, target - nums[0], curr + [nums[0]])
            helper(nums[1:], target, curr)
            
            return
        helper(nums, target, [])
        return res