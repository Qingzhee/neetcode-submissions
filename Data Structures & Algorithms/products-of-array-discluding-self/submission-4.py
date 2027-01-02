class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero = 0
        ans = []
        total = 1
        for i in nums:
            if i == 0:
                if zero == 0:
                    zero+=1
                else:
                    zero+=1
                continue
            else:
                total*=i

        if zero==1:
            for i in nums:
                if i != 0:
                    ans.append(0)
                else:
                    ans.append(total)
                
        elif zero >1:
            return [0]*len(nums)
        
        else:
            for i in nums:
                ans.append(int(total/i))

        return ans