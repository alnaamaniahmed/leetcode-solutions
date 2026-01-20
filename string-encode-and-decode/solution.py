class Solution:

    def encode(self, strs: List[str]) -> str:
        for i in range(len(strs)):
            strs[i] = str(len(strs[i])) + "#" + strs[i]
        result = "".join(strs)
        return result

    def decode(self, s: str) -> List[str]:
        decodeList = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            i = j + 1
            decodeList.append(s[i : i + length])
            i = i + length
        return decodeList
