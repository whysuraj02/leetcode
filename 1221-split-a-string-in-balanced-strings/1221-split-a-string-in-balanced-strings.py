class Solution:
    def balancedStringSplit(self, s: str) -> int:
        counter = 0
        count = 0
        for ch in s:
            if ch == "R":
                counter += 1
            else:
                counter -= 1
            if counter == 0:
                count += 1
        return count