class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # target - n = remainder
        # check if remainder is in hashmap
        # if it is, get the value
        # value = [index, element]
        # if it is not, set hashmap[remainder] = [index, n] 
        # i.e., [4, 5, 6] target = 10
        # n = 4
        # remainder = 10 - 4 = 6.
        # hashmap[6] = [0, 4]
        # n = 5
        # remainder = 10 - 5 = 5
        # hashmap[5] = [0, 5]
        # n = 6
        # remainder = 10 - 6 = 4


        hashmap = {}

        for i, n in enumerate(nums):
            f = hashmap.get(n, None)
            if f is not None and f[1] != n:
                return [f[0],i]

            remainder = target - n
            r = hashmap.get(remainder, None)
            if r is None:
                hashmap[remainder] = [i, n]

            