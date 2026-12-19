class Solution(object):
    def greatestLetter(self, s):
        """
        :type s: str
        :rtype: str
        """
        l=[]
        l1=[]
        for i in s:
            if i.islower():
                l.append(i)
            else:
                l1.append(i)
        k=[]
        for i in l:
            if i.upper() in l1:
                k.append(i.upper())
        if len(k)==0:
            return ""
        s="".join(map(str,k))
        o=[]
        for i in s:
            o.append(ord(i))
        return chr(max(o))
            
     



        