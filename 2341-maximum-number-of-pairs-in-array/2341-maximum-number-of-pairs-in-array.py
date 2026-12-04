class Solution:
    def numberOfPairs(self, nums: list[int]) -> list[int]:
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        pair = 0
        lo = 0
        for key in freq:
            pair += freq[key] // 2
            lo += freq[key] % 2
        
        return [pair,lo]
