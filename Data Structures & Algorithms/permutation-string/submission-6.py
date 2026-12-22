class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # permutation - the same characters reordered version
        # brute force is sort then window want to aim for O(n)
        # sliding window - substring
        # character count per window
        l = 0
        count_1 = {}
        count_2 = {}

        # s1 count
        for i in range(len(s1)):
            count_1[s1[i]] = count_1.get(s1[i], 0) + 1
        
        for r in range(len(s2)):
            # add right char to window
            count_2[s2[r]] = count_2.get(s2[r], 0) + 1

            # shrink if exceeds s1
            if r - l + 1 > len(s1):
                count_2[s2[l]] -= 1
                if count_2[s2[l]] == 0:
                    del count_2[s2[l]]
                l += 1
            # check for match
            if count_1 == count_2:
                return True                
        return False