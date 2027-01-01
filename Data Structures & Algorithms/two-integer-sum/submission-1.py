class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictt = {}
        for i in range(len(nums)):
            n = target - nums[i]
            if n not in dictt:
                dictt[nums[i]] = i
            else:
                return [dictt[n], i]
             