class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        ind = {}
        for i in range(len(list2)):
            ind[list2[i]] = i
        
        add = float('inf')
        result = []
        for i in range(len(list1)):
            if list1[i] in ind:
                addition = i + ind[list1[i]]
                if addition < add:
                    add = addition
                    result.clear()
                    result.append(list1[i])
                elif addition == add:
                    result.append(list1[i])
        return result
