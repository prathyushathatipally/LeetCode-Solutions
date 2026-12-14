class Solution(object):
    def findMaxK(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        l=[]
        l1=[]
        l3=[]
        maxi=nums[0]
        for i in range(len(nums)):
            if nums[i]<0:
                l.append(abs(nums[i]))
            if nums[i]>0:
                l1.append(nums[i])
        l3=l+l1
        if len(l)==0 or len(l1)==0:
            return -1
        maxi=-1
        for i in range(len(l)):
            if l[i] in l1:
                if l[i]>maxi:
                    maxi=l[i]
        return maxi
       
        