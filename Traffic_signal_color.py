# Problem: Traffic signals Color
# Platform: LeetCode
# Difficulty: Easy
# Topic: Math,String,Simulation
# Language: Python

#  Problem Description:
#You are given an integer timer representing the remaining time (in seconds) on a traffic signal.
#The signal follows these rules:
#If timer == 0, the signal is "Green"
#If timer == 30, the signal is "Orange"
#If 30 < timer <= 90, the signal is "Red"
#Return the current state of the signal. If none of the above conditions are met, return "Invalid".

#  Approach:
# 1. Check whether timer == 0. If true, return "Green".
#2. Otherwise, check whether timer == 30. If true, return "Orange".
#3. Check whether timer is greater than 30 and less than or equal to 90. If true, return "Red".
#4. If none of the conditions match, return "Invalid".

#  Time Complexity: O(1)
#  Space Complexity: O(1)
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer==0:
            return "Green"
        elif timer==30:
            return "Orange"
        elif timer>30 and timer<=90:
            return "Red"
        else:
            return "Invalid"
