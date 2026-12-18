class Solution:
    def numOfPairs(self, nums: list[str], target: str) -> int:
        # i = 0
        # n = len(nums)
        # count = 0
        # while i < n:
        #     for j in range(n):
        #         if i == j:
        #             continue
                
        #         if nums[i] + nums[j] == target:
        #             count += 1
        #     i += 1
        # return count

        freq = {}
        for num in nums:
            freq[num] = freq.get(num,0) + 1

        count = 0
        for num in nums:
            if target.startswith(num):
                remain = target[len(num):]
                if remain in freq:
                    if remain != num:
                        count += freq[remain]
                    else:
                        count += freq[remain] - 1
        return count

