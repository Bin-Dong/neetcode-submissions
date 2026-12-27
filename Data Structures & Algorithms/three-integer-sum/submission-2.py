class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = set()

        for fixed_index in range(0, len(nums)):
            fixed_num = nums[fixed_index]
            target = fixed_num * -1
            # two sums
            remainder_nums = nums[fixed_index+1:]
            left = 0
            right = len(remainder_nums) - 1
            while left < right:
                total = remainder_nums[left] + remainder_nums[right]
                if total > target:
                    right -= 1
                elif total < target:
                    left += 1
                elif total == target:
                    new_set = [fixed_num, remainder_nums[left], remainder_nums[right]]
                    output.add((fixed_num, remainder_nums[left], remainder_nums[right]))
                    left +=1
                else:
                    left +=1
        
        return [list(l) for l in output]


        