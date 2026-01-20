class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        myMap = {}
        for index, value in enumerate(nums):
            complement = target - value
            if complement in myMap:
                return [myMap[complement], index]
            else:
                myMap[value] = index