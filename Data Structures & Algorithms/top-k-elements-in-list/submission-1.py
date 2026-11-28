# [1, 2, 3, 2, 4, 1, 1, 1]; k = 2

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        frq = defaultdict()
        for n in nums: 
            if n in frq : 
                frq[n] += 1
            else : 
                frq[n] = 1
        while k > 0 : 
            current_highest = max(frq, key=frq.get)
            res.append(current_highest)
            frq[current_highest] = -1
            k -= 1
        return res
            