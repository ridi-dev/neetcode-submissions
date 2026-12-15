class Solution:    
    def subsets(self, nums: list[int]) -> List[int]:
        res = []
        subset = []
        def belt(idx):
            nonlocal res
            if idx == (len(nums)):
                res.append(subset.copy())
                return
            
            subset.append(nums[idx])
            belt(idx + 1)
            subset.pop()
            belt(idx + 1)

        belt(0)
        return res
        