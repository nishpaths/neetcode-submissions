class Solution:
    def isPalindrome(self, s: str) -> bool:
        text = s.lower()
        text = text.replace(" ", "")
        left = 0
        right = len(text) - 1
        isPalindrome = True

        while left < right:
            while left < right and  text[left].isalnum() != True:
                left += 1
            while left < right and text[right].isalnum() != True:
                right -=1 
            if text[left] != text[right]:
                return False
            left += 1
            right -= 1
        return isPalindrome