class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        result = 0
        l = 0
        check = set()

        for r in range(len(s)):
            while s[r] in check:
                check.remove(s[l])
                l +=1
            check.add(s[r])
            result = max(result, len(check))
        return result