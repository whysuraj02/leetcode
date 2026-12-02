class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        dic = {}
        n = len(nums)
        for i in range(n):
            if nums[i] not in dic:
                dic[nums[i]] = i
            else:
                if abs(dic[nums[i]] - i) <= k:
                    return True
                else:
                    dic[nums[i]] = i
        return False