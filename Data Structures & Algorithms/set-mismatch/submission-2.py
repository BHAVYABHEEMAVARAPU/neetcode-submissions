class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        l=[]
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1
        for num in nums:
            if freq[num]>1:
                l.append(num)
                break
        for i in range(1,len(nums)+1):
            if i not in freq:
                l.append(i)
                break
        return l