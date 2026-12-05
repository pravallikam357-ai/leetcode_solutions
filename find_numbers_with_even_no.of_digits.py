# Problem: Find Numbers wiwth even no.of Digits
#Platform: LeetCode
# Difficulty: Easy
# Topic: Arrays Math
# Language: Python

#  Problem Description:
# Given an array nums of integers, return how many of them contain an even number of digits.
# Approach:
# check the count of all digits and if even then add the count 
# Time Complexity: O(nxd)
# Space Complexity: O(d)
class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        c=0
        for i in nums:
            if len(str(i))%2==0:
                c+=1
        return c
