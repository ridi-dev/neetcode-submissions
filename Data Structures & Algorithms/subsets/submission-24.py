class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def helper(nums, subset):
            nonlocal res
            if not nums:
                res.append(subset)
                return
            
            helper(nums[1:], subset + [nums[0]])
            helper(nums[1:], subset + [])
        
        helper(nums, [])
        return res