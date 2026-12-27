class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [nums[0]]
        # do prefix first.
        prefix = nums[0]
        for n in range(1, len(nums)):
            output.append(nums[n] * prefix)
            prefix = nums[n] * prefix

        # backwards
        output[-1] = output[-2]
        postfix = nums[-1]

        for n in range(len(output)-2, 0, -1):
            output[n] = output[n - 1] * postfix
            postfix = postfix * nums[n]

        output[0] = postfix

        return output

        

        

        # [1, 2, 3, 4]
        # [1, 2, 6, 24]
        # postfix = 4
        # [ ,  , 8 , 6]


        # [24, 12, 8, 6]
        # # postfix
        # 24
        # [24, 12, 8, 6]