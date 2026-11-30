class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left, right, res = [1] + nums, nums + [1], [1]*len(nums)

        # [1, 1, 2, 8, 48]
        i = 1
        while i < len(left) : 
            left[i] = left[i] * left[i - 1]
            i += 1

        # [48, 48, 24, 6, 1]
        i = len(right) - 2
        while i >= 0 : 
            right[i] = right[i] * right[i+1]
            i -= 1

        for i in range(len(nums)) :
            res[i] = left[i] * right[i + 1]
        
        return res

        
