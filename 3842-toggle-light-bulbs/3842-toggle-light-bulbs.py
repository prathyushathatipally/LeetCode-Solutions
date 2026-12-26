class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        l=[]
        for i in range(len(bulbs)):
            if bulbs.count(bulbs[i])%2!=0 and bulbs[i] not in l:
                l.append(bulbs[i])
        return sorted(l)

        