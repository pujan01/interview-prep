class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSets = set(nums)
        seen = set()
        res = 0 
        for num in nums:
            if num in seen: 
                continue 
            if num - 1 not in numSets:
                count = 0 
                it = num
                seen.add(num)
                while it in numSets:
                    count += 1
                    it += 1
                res = max(res, count)
        return res
                