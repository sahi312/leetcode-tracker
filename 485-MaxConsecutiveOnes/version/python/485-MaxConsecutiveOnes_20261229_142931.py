# Last updated: 12/29/2026, 2:29:31 PM
1class Solution:
2    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
3        count=0
4        m=0
5        for i in range(len(nums)):
6            if(nums[i]==1):
7                count +=1
8                m=max(m,count)
9            else:
10                count = 0
11        return m
12        