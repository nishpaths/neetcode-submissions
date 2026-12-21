class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False

        s_dict = {}

        for letter in s:
            if letter in s_dict:
                s_dict[letter]+=1
            else:
                s_dict[letter] = 1       
        
        for letter in t:
            if letter not in s_dict or s_dict[letter] == 0:
                return False
            else:
                s_dict[letter] -= 1
        return True