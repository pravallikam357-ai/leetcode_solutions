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
