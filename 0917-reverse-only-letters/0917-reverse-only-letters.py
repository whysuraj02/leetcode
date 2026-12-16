class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        lst = list(s)
        n = len(lst)
        l = 0
        r = n - 1
        # we can also check  using .isalpha()
        while l <= r:
            if not (65 <= ord(lst[l]) <= 90 or 97 <= ord(lst[l]) <= 122):
                l += 1
            elif not (65 <= ord(lst[r]) <= 90 or 97 <= ord(lst[r]) <= 122):
                r -= 1
            else:
                lst[l],lst[r] = lst[r],lst[l]
                l += 1
                r -= 1
        return "".join(lst)
