class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1,2,4,6]
        #  [1,1, 2, 8]
        #  [48,24, 6, 1]
        arr = [1]*len(nums)
        res = [1]*len(nums)
        for i in range(1, len(nums)):
            arr[i] = arr[i-1] * nums[i-1]
        for i in range(len(nums) -2, -1, -1):
            res[i] = res[i+1] * nums[i+1]
        for i in range(len(nums)):
            res[i] = res[i] * arr[i]
        return res 

