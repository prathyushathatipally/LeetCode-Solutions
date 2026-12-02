class Solution(object):
    def isMonotonic(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        s=sorted(nums)
        k=sorted(nums,reverse=True)
        if nums==s or nums==k:
            return True
        return False
        