class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left <= right:
            print(s.charAt(left))
            print(s.charAt(right))
            print("-")
            if s.charAt(left) == s.charAt(right):
                left+=1
                right-=1
            else:
                return False

        return True