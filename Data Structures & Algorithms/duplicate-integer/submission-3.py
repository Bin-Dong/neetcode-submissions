class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        deduped = set(nums)
        if len(deduped) == len(nums):
            return False
        
        return True