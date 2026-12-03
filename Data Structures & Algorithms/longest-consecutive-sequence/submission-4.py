class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        longest = 0

        for n in numset:
            if n - 1 not in numset:
                cur = n
                length = 1
                while cur + 1 in numset:
                    cur += 1
                    length += 1
                longest = max(longest, length)

        return longest