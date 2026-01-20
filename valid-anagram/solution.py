class Solution:
    def mapCreator(self, value: str) -> dict:
        hshMap = {}
        for letter in value:
            hshMap[letter] = hshMap.get(letter, 0) + 1
        return hshMap
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            firstStringMap = self.mapCreator(s)
            secondStringMap = self.mapCreator(t)
        
        return firstStringMap == secondStringMap