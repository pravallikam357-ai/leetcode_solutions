# Problem: Largest Number
# Platform: LeetCode
# Difficulty: Medium
# Topic: Arrays,Strings,Greedy,Sorting
# Language: Python

#  Problem Description:
# Given a list of non-negative integers nums, arrange them such that they form the largest number and return it.
#Since the result may be very large, so you need to return a string instead of an integer.
#  Approach:
# Convert integers to strings: Use map(str, nums) so we can concatenate the numbers.
#Sort the numbers: Use nums.sort(key=lambda x: x * 10, reverse=True) to repeat each string 10 times and sort in descending order.
#Build the result: Use a for loop to concatenate the sorted strings into s.
#Handle zeros: If the result starts with "0", return "0" to handle cases such as [0, 0]. Otherwise, return s.

#  Time Complexity: O(n^2k) n=no.of elements in nums k=max no.of digits in any number
#  Space Complexity: O(nk)
class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        nums = list(map(str, nums))
        nums.sort(key=lambda x: x * 10, reverse=True)

        s = ""
        for i in range(len(nums)):
            s += nums[i]

        if s[0] == "0":
            return "0"
        return s
