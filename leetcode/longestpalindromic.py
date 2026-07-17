class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        if not s or len(s) == 0:
            return ""

        def expandAroundCenter(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return s[left + 1:right]

        longest = ""
        for i in range(len(s)):
            p1 = expandAroundCenter(i, i)
            if len(p1) > len(longest):
                longest = p1

            p2 = expandAroundCenter(i, i + 1)
            if len(p2) > len(longest):
                longest = p2

        return longest