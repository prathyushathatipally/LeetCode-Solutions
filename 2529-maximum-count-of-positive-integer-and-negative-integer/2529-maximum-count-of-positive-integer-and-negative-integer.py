class Solution(object):
    def maximumCount(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        c=0
        c1=0
        for i in range(len(nums)):
            if nums[i]>0:
                c+=1
            elif nums[i]<0:
                c1+=1
        return max(c,c1)
