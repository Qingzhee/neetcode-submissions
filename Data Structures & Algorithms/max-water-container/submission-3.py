class Solution:
    def maxArea(self, heights: List[int]) -> int:
        cur_max = 0
        i = 0
        j = len(heights)-1
        while i < j:
            cur = (j-i)* min(heights[i], heights[j])
            cur_max = max(cur, cur_max)

            if heights[i]< heights[j]:
                i+=1
            else:
                j-=1

        return cur_max