class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        freq = {}
        for i in range(len(nums2)):
            freq[nums2[i]] = i
        result = []
        for num in nums1:
            index = freq[num]
            for i in nums2[index+1:]:
                if i > num:
                    result.append(i)
                    break
            else:
                result.append(-1)
        return result


