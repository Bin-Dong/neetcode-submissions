class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for i, n in enumerate(nums):
            for j, y in enumerate(nums[i+1:]):
                if n == y:
                    return True
        return False