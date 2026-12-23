class Solution(object):
    def firstUniqueEven(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        l=[]
        for i in range(len(nums)):
            if nums[i]%2==0 and nums.count(nums[i])==1:
                l.append(nums[i])
        if len(l)==0:
            return -1
        return l[0]
        