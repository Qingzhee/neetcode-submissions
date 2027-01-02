class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        front = []
        back = []
        f, b = 1,1
        for i in nums:
            cur = i*f
            front.append(cur)
            f = cur

        for j in range(len(nums)-1, -1,-1):
            cur = nums[j]*b
            back.append(cur)
            b = cur

        back = back[::-1] 

        ans = [back[1]]

        for i in range(1, len(back)-1):
            ans.append(front[i-1]*back[i+1])

        ans.append(front[-2])
        return ans



