class Solution(object):
    def divideString(self, s, k, fill):
        """
        :type s: str
        :type k: int
        :type fill: str
        :rtype: List[str]
        """
        l=[]
        for i in range(0,len(s),k):
            l.append(s[i:i+k])
        for i in range(len(l)):
            if len(l[i])!=k:
                m=l[i]+(fill*(k-len(l[i])))
                l[i]=m
        return l

        