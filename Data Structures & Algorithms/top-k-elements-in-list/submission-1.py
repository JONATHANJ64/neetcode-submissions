class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # frequency map with hashmap
        # use array slicing for top elements
        freq = {}
        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1
        return sorted(freq, key=freq.get, reverse=True)[:k]