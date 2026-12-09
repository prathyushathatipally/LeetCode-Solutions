class Solution(object):
    def minimumOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        k=[]
        c=0
        for i in range(len(nums)):
            if nums[i] not in k:
                k.append(nums[i])
        for i in range(len(k)):
            if k[i]!=0:
                c+=1
        return c