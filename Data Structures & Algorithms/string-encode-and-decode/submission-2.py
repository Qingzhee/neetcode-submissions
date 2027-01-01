class Solution:

    def encode(self, strs: List[str]) -> str:
        for i in range(len(strs)):
            strs[i] = str(len(strs[i])) + "#" +strs[i]
        return "".join(strs)


    def decode(self, s: str) -> List[str]:
        n = len(s)
        i = 0
        arr = []
        while i < n:
            end = i
            while s[end] != "#":
                end+=1
            cur_len = int(s[i:end])
            arr.append(s[end+1: end+1+cur_len])
            i = end + 1 + cur_len

        return arr