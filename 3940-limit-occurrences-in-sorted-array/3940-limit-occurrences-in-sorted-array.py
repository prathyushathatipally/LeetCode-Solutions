class Solution(object):
    def limitOccurrences(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        l=[]
        for i in nums:
            if l.count(i)<k:
                l.append(i)
        return l