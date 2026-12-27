class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i, n in enumerate(nums):
            f = hashmap.get(n, None)
            if f is not None:
                return [f,i]

            remainder = target - n
            r = hashmap.get(remainder, None)
            if r is None:
                hashmap[remainder] = i

            