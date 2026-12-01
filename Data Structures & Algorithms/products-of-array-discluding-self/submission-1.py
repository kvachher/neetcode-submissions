class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]*len(nums)
        left = 1

        # [1, 1, 2, 8]
        # [48, 24, 6, 1]
        i = len(nums) - 1
        while i >= 0 :
            if i + 1 < len(nums) : 
                res[i] = nums[i + 1] * res[i+1]
            else : 
                res[i] = 1
            i -= 1
        
        for i in range(len(nums)) :
            if i >= 1 : 
                left *= nums[i - 1]
                res[i] *= left
            
        
        return res

        
