class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window - dynamic
        # max variable, l variable
        # append to a list each char while not in list
        # if in list of chars does have element
        # new max check
        # clean window new pointers
        max_s = 0
        l = 0
        window = set() # unique
        for r in range(len(s)):
            while s[r] in window:
                window.remove(s[l])
                l += 1
            window.add(s[r])
            max_s = max(r - l + 1, max_s)
            r += 1
        return max_s
        # Input: s = "zxyzxyz"
        # zxy not in window
        # max_s = 3
        # xy then xyz