class Solution:
    def longestPalindrome(self, s: str) -> str:
        start, end = 0, 0

        def expand(l, r):
            nonlocal start, end

            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1

            if r - l - 1 > end - start:
                start = l + 1
                end = r

        for i in range(len(s)):
            expand(i, i)      # Odd length
            expand(i, i + 1)  # Even length

        return s[start:end]