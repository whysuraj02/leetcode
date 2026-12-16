class Solution:
    def minSteps(self, s: str, t: str) -> int:
        s_freq = {}
        t_freq = {}
        i = 0
        n = len(s)
        while i <n:
            s_freq[s[i]] = s_freq.get(s[i], 0) + 1
            t_freq[t[i]] = t_freq.get(t[i], 0) + 1
            i += 1
        ans = 0
        for ch in t_freq:
            if ch not in s_freq:
                ans += t_freq[ch]
            else:
                if t_freq[ch] > s_freq[ch]:
                    ans += t_freq[ch] - s_freq[ch]
        
        return ans

        