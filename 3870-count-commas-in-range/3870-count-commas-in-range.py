class Solution(object):
    def countCommas(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n<1000:
            return 0
        c=0
        for i in range(1000,n+1):
            if i<100000000:
                c+=1
            else:
                c+=2
        return c

        



        