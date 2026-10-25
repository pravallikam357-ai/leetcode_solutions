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
