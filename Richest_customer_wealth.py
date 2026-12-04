# Problem: Richest Customer Wealth
# Platform: LeetCode
# Difficulty: Easy
# Topic: Arrays,Matrix
# Language: Python

#  Problem Description:
# You are given an m x n integer grid accounts where accounts[i][j] is the amount of money the i​​​​​​​​​​​th​​​​ customer has in the j​​​​​​​​​​​th​​​​ bank. Return the wealth that the richest customer has.
#A customer's wealth is the amount of money they have in all their bank accounts. The richest customer is the customer that has the maximum wealth.
#  Approach:
# Initialize high = 0 to store the maximum wealth.
#The outer loop for i in accounts iterates through each customer.
#Initialize c = 0 to calculate the current customer's wealth.
#The inner loop for j in i adds all the bank balances of that customer.
#Compare c with high.
#- If high > c, continue to the next customer.
#- Otherwise, update high = c.
#Return high after checking all customers
#  Time Complexity: O(mxn)
#  Space Complexity: O(1)
class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        high=0
        for i in accounts:
            c=0
            for j in i:
                c=c+j
            if high>c:
                continue
            else:
                high=c
        return high
