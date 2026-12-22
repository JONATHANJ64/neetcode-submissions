class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
        - shortest substring - min window
        - shortest substring in s which has the following:
          - every char in t (duplicates included)
        - if substring does not exist return ""
        """
        if len(t) > len(s):
            return ""
        count_t = {}
        count_s = {}
        for char in t:
            count_t[char] = count_t.get(char, 0) + 1

        have, need = 0, len(count_t)
        res = [-1, -1]
        res_length = float("inf")
        l = 0
        for r in range(len(s)):
            count_s[s[r]] = count_s.get(s[r], 0) + 1
            # Check the current character's frequency requirement 
            if s[r] in count_t and count_s[s[r]] == count_t[s[r]]:
                have += 1
            # while the window is valid, shrink left
            while have == need:
                if (r - l + 1) < res_length:
                    res = [l, r]
                    res_length = r - l + 1
                # Pop the leftmost character from the window
                count_s[s[l]] -= 1
                if s[l] in count_t and count_s[s[l]] < count_t[s[l]]:
                    have -= 1
                l += 1
        l, r = res
        if res_length != float("inf"):
            return s[l : r + 1]
        else:
            return ""