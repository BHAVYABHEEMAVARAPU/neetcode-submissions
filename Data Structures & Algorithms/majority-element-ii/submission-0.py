class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n=len(nums)
        l=[]
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1
        for num in nums:
            if freq[num]>n/3:
                if num not in l:
                    l.append(num)
        return l

        