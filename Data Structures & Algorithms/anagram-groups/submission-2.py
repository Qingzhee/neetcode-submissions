class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        book = {}
        ans = []
        n = 0
        for i in strs:
            holder = i
            i = list(i)
            i.sort()
            i = str(i)

            if i not in book:
                book[i] = n
                n+=1
                ans.append([holder,])
            else:
                ans[book[i]].append(holder)
        return ans