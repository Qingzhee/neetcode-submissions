class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        book = set(nums)
        cur_max = 0

        for i in book:
            if i-1 not in book:
                cur = 1

                while i+1 in book:
                    cur+=1
                    i+=1

                cur_max = max(cur_max, cur)

        return cur_max
