class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1
        while l >= 0 and r >= 0 and r > l : 
            local_sum = numbers[l] + numbers[r]
            if local_sum > target : 
                r -= 1
            if local_sum < target : 
                l += 1
            elif local_sum == target :  
                return [l+1, r+1]

        return []