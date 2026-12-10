class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        freq = {}
        for word in words:
            freq[word] = freq.get(word,0) +1

        sorted_freq = sorted(freq.items(),key =lambda x:(-x[1],x[0]))
        ans = []
        for word,count in sorted_freq[:k]:
            ans.append(word)
        return ans