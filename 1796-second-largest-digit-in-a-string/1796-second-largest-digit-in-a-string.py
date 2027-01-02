class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        l=[]
        for i in s:
            if i.isdigit():
                l.append(i)
        k=[]
        for i in range(len(l)):
            if l[i] not in k:
                k.append(l[i])
        m=sorted(k,reverse=True)
        if len(k)==1 or len(k)==0:
            return -1
        return int(m[1])        

        