class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setNums = set(nums)
        max_counter = 0

        for n in setNums:
            counter = 1
            # bail early
            if (n - 1) in setNums:
                continue
            for i in range(1, len(nums)):
                find = n + i
                if find in setNums:
                    counter +=1
                else: 
                    break
            if counter > max_counter:
                max_counter = counter

        return max_counter
