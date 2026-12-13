class Solution:
    def mostFrequent(self, nums: list[int], key: int) -> int:
        freq = {}
        ans = 0
        count = 0
        for i in range(len(nums)-1):
            if nums[i] == key:
                if nums[i+1] in freq:
                    freq[nums[i+1]] += 1
                    if freq[nums[i+1]] > count:
                        count = freq[nums[i+1]]
                        ans = nums[i+1]
                else:
                    freq[nums[i+1]] = 1
                    if freq[nums[i+1]] > count:
                        count = freq[nums[i+1]]
                        ans = nums[i+1]
        return ans
        
