class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while(True):
            leftNum = numbers[left]
            rightNum = numbers[right]

            total = leftNum + rightNum
            
            if total > target:
                right -=1
            elif total < target:
                left +=1
            else:
                return [left + 1, right + 1]
