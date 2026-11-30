class Solution(object):
    def checkString(self, s):
        """
        :type s: str
        :rtype: bool
        """
        l=[]
        for i in s:
            l.append(ord(i))
        if sorted(l)==l:
            return True
        return False