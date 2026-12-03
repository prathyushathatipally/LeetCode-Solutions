class Solution(object):
    def countMonobit(self, n):
        """
        :type n: int
        :rtype: int
        """
        l=[]
        for i in range(0,n+1):
            l.append(i)
        m=[]
        for i in range(len(l)):
            k=bin(i)[2:]
            m.append(k)
        c=0
        for i in range(len(m)):
            if m[i].count("1")==len(m[i]) or m[i].count("0")==len(m[i]):
                c+=1
        return c
        