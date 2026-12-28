class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        # first approach
        xor = start ^ goal
        count = 0
        for i in range(0,32):
            if xor & (1<<i) != 0:
                count += 1
        return count

        # Second approach
        # xor = start ^ goal
        # count = 0
        # while xor > 0:
        #     if xor % 2 == 1:
        #         count += 1
        #     xor = xor // 2
        # return count