class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        """[1,2,3] and [1,2,3,3] if there is a duplicate the len(original arr) wouldn't equal the set of the original array"""
        return len(nums) != len(set(nums))