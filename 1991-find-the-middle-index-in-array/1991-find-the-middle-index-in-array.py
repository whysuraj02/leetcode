class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        tot  = sum(nums)
        left_sum = 0
        for i in range(len(nums)):
            right_sum = tot - left_sum - nums[i]
            if left_sum == right_sum:
                return i
            else:
                left_sum += nums[i]
        return -1