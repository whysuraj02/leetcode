class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # for num in nums:
        #     if nums.count(num) == 1:
        #         return num

        # Bit Manipulation

        ans = 0
        for num in nums:
            ans = ans ^ num
        return ans

        # hashmap
        # freq = {}
        # for num in nums:
        #     freq[num] = freq.get(num,0) +1

        # for key in freq:
        #     if freq[key] == 1:
        #         return key
