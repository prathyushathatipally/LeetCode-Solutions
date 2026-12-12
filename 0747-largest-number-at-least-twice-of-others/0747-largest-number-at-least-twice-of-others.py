class Solution(object):
    def dominantIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        s=sorted(nums)
        k=s[-1]
        for i in range(len(s)-1):
            if k<2*s[i]:
                return -1
        return nums.index(k)

     
        