class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n=len(nums)
        tot=(n*(n+1))//2
        sum=0
        for i in range(len(nums)):
            sum+=nums[i]
        return tot-sum
        