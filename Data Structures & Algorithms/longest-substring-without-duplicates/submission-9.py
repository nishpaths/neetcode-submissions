class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "":
            return 0

        max_length = 1
        l = 0
        r = 1

        while r < len(s):
            if s[r] not in s[l:r]:
                max_length = max((r-l)+1, max_length)
                r += 1
            else:
                while s[r] in s[l:r]:
                    l += 1 
        return max_length