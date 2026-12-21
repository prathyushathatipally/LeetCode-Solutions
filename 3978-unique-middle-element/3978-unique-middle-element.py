class Solution(object):
    def isMiddleElementUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        l=[]
        for i in range(len(nums)):
            k=nums[len(nums)//2]
            if nums.count(k)>1:
                return False

        return True




        