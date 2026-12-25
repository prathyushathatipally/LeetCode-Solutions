class Solution(object):
    def maximizeExpressionOfThree(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        l=[]
        for i in range(len(nums)):
            for j in range(len(nums)):
                for k in range(len(nums)):
                    if i!=j!=k:
                        m=nums[i]+nums[j]-nums[k]
                        l.append(m)
        return max(l)