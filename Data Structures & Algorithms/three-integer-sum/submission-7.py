class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()

        for i, num in enumerate(nums):
            target = 0 - num 
            l = i + 1
            r = len(nums) - 1
            while l < r: 
                if nums[l] + nums[r] == target:
                    res.add((num, nums[l], nums[r]))
                    r -= 1
                    l += 1
                elif nums[l] + nums[r] > target:
                    r -= 1
                else:
                    l += 1
        return list(res)