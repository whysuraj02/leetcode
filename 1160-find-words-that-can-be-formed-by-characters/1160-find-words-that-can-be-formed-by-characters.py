class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        charfreq = {}
        for ch in chars:
            if ch not in charfreq:
                charfreq[ch] = 1
            else:
                charfreq[ch] += 1
        ans = 0 
        for word in words:
            l = len(word)
            found = True
            temp = charfreq.copy()
            for ch in word:
                if ch in temp:
                    if temp[ch] > 0:
                        temp[ch] -= 1
                    else:
                        found = False
                else:
                    found = False
            if found:
                ans += l
        return ans


                        