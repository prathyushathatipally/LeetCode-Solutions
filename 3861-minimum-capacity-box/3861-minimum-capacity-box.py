class Solution(object):
    def minimumIndex(self, capacity, itemSize):
        """
        :type capacity: List[int]
        :type itemSize: int
        :rtype: int
        """
        l=[]
        l1=[]
        for i in range(len(capacity)):
            if capacity[i]>=itemSize:
                l.append(capacity[i])
        if len(l)==0:
            return -1
        k=min(l)
        l1=capacity.index(k)
        return l1
       


        