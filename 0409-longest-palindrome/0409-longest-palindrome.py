class Solution:
    def longestPalindrome(self, s: str) -> int:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch,0) +1
        
        count = 0
        odd_count = 0
        for key in freq:
            if freq[key] % 2 == 0:
                count += freq[key]
            else:
                if odd_count < 1:
                    count += freq[key]
                    odd_count += 1
                else:
                    count += freq[key] - 1

        return count