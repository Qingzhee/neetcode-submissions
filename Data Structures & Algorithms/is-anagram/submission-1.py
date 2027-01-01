class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n = 0
        dictt = {}
        for i in s:
            if i not in dictt:
                n+=1
                dictt[i] = 1
            else:
                dictt[i] = dictt[i]+1
        
        for j in t:
            if j not in dictt:
                return False
            if dictt[j] == 0:
                return False
            else:
                dictt[j] = dictt[j]-1
                if dictt[j] == 0:
                    n-=1

        if n ==0:
            return True

        return False