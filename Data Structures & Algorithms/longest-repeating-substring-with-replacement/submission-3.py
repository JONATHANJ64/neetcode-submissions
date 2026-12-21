class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # find the length of the max length of string s
        # sliding window - O(n)
        # maintain a single window [l, r] using a frequency map (count).
        # window length − max frequency in window ≤ k
        # if number exceeds k move to the left by shrinking window
        longest = 0
        l = 0
        count = {}
        max_freq = 0

        for r in range(len(s)):
            # add right char to character count
            count[s[r]] = count.get(s[r], 0) + 1
            max_freq = max(max_freq, count[s[r]])
            # if replacement needed > k shrinking
            while (r - l + 1) - max_freq > k:
                count[s[l]] -= 1
                l += 1
            longest = max(longest, r - l + 1)

        return longest