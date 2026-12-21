class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # at most k char replacements
        # longest = max
        # substring = windows
        # distinct characters / find length with k = variable
        count = {}
        longest = 0
        l = 0
        max_freq = 0
        # O(n) - sliding window using char counts
        for r in range(len(s)):
            # add s[r] to count
            count[s[r]] = count.get(s[r], 0) + 1
            max_freq = max(max_freq, count[s[r]])
            # if size > k
            if (r - l + 1) - max_freq > k:
                count[s[l]] -= 1
                l += 1
            longest = max(longest, r - l + 1)

        return longest