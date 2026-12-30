# Problem: Group Anagrams
# Platform: LeetCode
# Difficulty: Medium
# Topic: Arrays,Hash tables,Strings,Sorting
# Language: Python

# Problem Description:
# Given an array of strings strs, group the anagrams together. You can return the answer in any order.

#  Approach:
# 1. Create an empty dictionary called res.
#2. Iterate through every string in the input list.
#3. Sort each string alphabetically using sorted(i).
#4. Join the sorted characters into a string using ''.join().
#5. Use the sorted string as the dictionary key.
#6. If the key doesn't exist, create an empty list.
#7. Append the original word to that key.
#8. Finally, return all dictionary values as a list.

#  Time Complexity: O(N X KlogK)
#  Space Complexity: O(N X K)
# N = Number of strings.
# K = Maximum length of a string.
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = {}

        for i in strs:
            x = ''.join(sorted(i))

            if x not in res:
                res[x] = []

            res[x].append(i)

        return list(res.values())
