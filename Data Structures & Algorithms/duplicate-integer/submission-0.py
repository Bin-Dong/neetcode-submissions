class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for n in nums:
            for y in nums[n:]:
                if n == y:
                    return True
        return False