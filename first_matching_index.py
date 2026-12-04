# Problem: First Matching Index
# Platform: LeetCode
# Difficulty: Easy
# Topic: Two pointers,Strings
# Language: Python

#  Problem Description:
# You are given a string s of length n consisting of lowercase English letters.
#Return the smallest index i such that s[i] == s[n - i - 1].
#If no such index exists, return -1.
#  Approach:
#i starts from index 0.
#len(s)-i-1 calculates the corresponding index from the end.
#If both characters match, you immediately return index i.
#If no matching position is found, return -1.

#  Time Complexity: O(n)
#  Space Complexity: O(1)
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        for i in range(len(s)):
            if s[i]==s[len(s)-i-1]:
                return i
        return -1
