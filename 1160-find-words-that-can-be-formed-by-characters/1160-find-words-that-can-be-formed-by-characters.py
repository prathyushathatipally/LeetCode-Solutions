class Solution(object):
    def countCharacters(self, words, chars):
        """
        :type words: List[str]
        :type chars: str
        :rtype: int
        """
        total=0
        l=[]
        for i in range(len(words)):
            c=0
            for j in range(len(words[i])):
                if words[i][j] in chars:
                    if words[i].count(words[i][j])<=chars.count(words[i][j]):
                        c+=1
                if c==len(words[i]):
                    total+=len(words[i])
        return total


                    
        