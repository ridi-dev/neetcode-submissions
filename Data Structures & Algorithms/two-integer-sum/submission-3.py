class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            sec = target - num
            if sec in seen:
                return [seen[sec], i]
            seen[num] = i
        