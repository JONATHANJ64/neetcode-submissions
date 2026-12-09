from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # frequency map
        # if len(s) != len(t):
        #     return False
        # s_map = {}
        # t_map = {}
        # for char in s_map:
        #     if char not in s_map:
        #         s_map[char] = 1
        #     else:
        #         s_map[char] += 1
        # for char in t_map:
        #     if char not in t_map:
        #         t_map[char] = 1
        #     else:
        #         t_map[char] += 1
        # if s_map == t_map:
        #     return True
        # else:
        #     return False
        if Counter(s) == Counter(t):
            return True
        else:
            return False
        