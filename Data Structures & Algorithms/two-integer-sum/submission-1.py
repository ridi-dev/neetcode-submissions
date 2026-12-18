class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            if num in seen:
                first_idx = seen[num]
                second_idx = i
                if nums[first_idx] + num == target:
                    return [first_idx] + [second_idx]
            seen[num] = i
        
        for num in nums:
            sec = target - num
            if sec == num:
                continue
            if sec in seen:
                return [seen[num]] + [seen[sec]]
        