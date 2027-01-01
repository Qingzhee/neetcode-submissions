class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        n = 0
        outer_dictt = {}
        ans = []
        for i in range(len(strs)):
            inner_dictt = {}
            for j in strs[i]:
                inner_dictt[j] = inner_dictt.get(j,0)+1
            counts = []
            for k,v in inner_dictt.items():
                counts.append((k, v))
            counts.sort()
            counts = tuple(counts)
            if counts not in outer_dictt:
                outer_dictt[counts] = n
                n+=1
                ans.append([strs[i],])
            else:
                ans[outer_dictt[counts]].append(strs[i])
        return ans