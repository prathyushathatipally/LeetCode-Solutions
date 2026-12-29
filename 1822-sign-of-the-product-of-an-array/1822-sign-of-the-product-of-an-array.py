class Solution(object):
    def arraySign(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        for i in range(len(nums)):
            if nums[i]==0:
                return 0
        p=1
        l=[]
        c=0
        for i in range(len(nums)):
            if nums[i]<0:
                c+=1
        if c%2==0:
            return 1
        return -1
        
        
        

        