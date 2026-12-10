class Solution:
    # get array of strings return string
    def encode(self, strs: List[str]) -> str:
        result = ""
        # append structure: # then number then word
        for word in strs:
            result += str(len(word)) + "#" + word
        return result
    # get string and return array of strings
    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        length = ""
        while i < len(s):
            while s[i].isnumeric():
                length += s[i]
                i += 1
            if s[i] == "#":
                i += 1
                result.append(s[i:int(length) + i])
            i += int(length)
            length = ""
        return result
        # #2cs#10abscdefghij
        # true, i = 1
        # length = "2", i = 2
        # append to result s[2:4]
        # i = 5, length = 0