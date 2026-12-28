class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        pre_sum = [0] * len(nums)
        pre_sum[0] = nums[0]
        for i in range(1,len(nums)):
            pre_sum[i] = pre_sum[i-1] + nums[i]
        
        return pre_sum