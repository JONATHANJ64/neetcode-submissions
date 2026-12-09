class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # array of arrays
        #k/v is sorted word and value []
        group = {}
        for word in strs:
            sorted_word = tuple(sorted(word))
            if sorted_word not in group:
                group[sorted_word] = [word]
            else:
                group[sorted_word] += [word]
        return list(group.values())