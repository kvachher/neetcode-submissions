# [1, 2, 3, 2, 4, 1, 1, 1]; k = 2

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hp, res = [], []
        frq = Counter(nums)
        
        for f in frq :
            heapq.heappush(hp, (-frq[f], f))
        
        while k > 0 : 
            _, num = heapq.heappop(hp)
            res.append(num)
            k -= 1

        return res
            