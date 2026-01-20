class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        dic = {}
        for num in nums:
            dic[num] = dic.get(num, 0) + 1
        
        bucket = [[] for _ in range(len(nums) + 1)]

        for key, value in dic.items():
            bucket[value].append(key)
        result = []
        for i in range(len(bucket) - 1, 0, -1):
            for j in bucket[i]:
                result.append(j)
                if len(result) == k:
                    return result
        return result