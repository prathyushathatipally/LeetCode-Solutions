class Solution(object):
    def sumIndicesWithKSetBits(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        l=[]
        for i in range(len(nums)):
            l.append(bin(i)[2:])
        m=[]
        for i in range(len(l)):
            if l[i].count("1")==k:
                m.append(nums[i])
        return sum(m)

        