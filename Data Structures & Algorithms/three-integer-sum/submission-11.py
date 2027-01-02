class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        book = {}

        for i in range(len(nums)):
            book[nums[i]] = i

        ans = []

        for j in range(len(nums)-2):
            if j>0:
                if nums[j] == nums[j-1]:
                    continue
            for q in range(j+1, len(nums)-1):
                if q > j+1 and nums[q] == nums[q-1]:
                    continue 
                target = -nums[j] - nums[q]
                if target in book:
                    if book[target] > q:
                        ans.append([nums[j], nums[q], target])
        return ans
