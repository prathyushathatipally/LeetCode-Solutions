class Solution(object):
    def returnToBoundaryCount(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        l1=[]
        s=0
        for i in range(len(nums)):
                s+=nums[i]
                l1.append(s)
        c=0
        for i in range(len(l1)):
            if l1[i]==0:
                c+=1
        return c


        