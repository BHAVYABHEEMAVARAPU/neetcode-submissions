class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        con=0
        if nums[0]==1:
            c=1
        else:
            c=0
        for i in range(len(nums)):
            if nums[i]==1:
                if i!=0:
                    c+=1
                con=max(c,con)
            elif nums[i]!=1:

                c=0
        return con


