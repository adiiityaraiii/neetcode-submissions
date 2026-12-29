class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lastSeen = {}
        left = 0
        maxLen = 0

        for i in range(len(s)):
            if s[i] in lastSeen:
                left = max(left, lastSeen[s[i]] + 1)

            maxLen = max(maxLen, i - left + 1)
            lastSeen[s[i]] = i

        return maxLen