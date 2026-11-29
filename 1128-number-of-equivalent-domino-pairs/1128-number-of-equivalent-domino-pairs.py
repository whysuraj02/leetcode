class Solution:
    def numEquivDominoPairs(self, dominoes: list[list[int]]) -> int:
        # my_list = []
        # for pair in dominoes:
        #     pair.sort()
        #     my_list.append(pair)

        # freq = {}
        # for pair in my_list:
            
        #     freq[tuple(pair)] = freq.get(tuple(pair),0) + 1
        
        # count = 0
        # for key in freq:
        #     if freq[key] > 1:
        #         count += freq[key] * (freq[key]-1) // 2
        # return count
        
        freq = {}
        count = 0
        for pair in dominoes:
            a = min(pair)
            b = max(pair)
            key = a * 10 + b
            if key not in freq:
                freq[key] = 1
            else:
                count += freq[key]
                freq[key] += 1
                
        return count
        
