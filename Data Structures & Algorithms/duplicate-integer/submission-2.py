class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for i, n in enumerate(nums):
            for y in nums[i+1:]:
                if n == y:
                    return True
        return False