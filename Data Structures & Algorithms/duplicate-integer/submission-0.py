class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        batch = set()
        for n in nums: 
            if n in batch : 
                return True
            else : 
                batch.add(n)

        return False