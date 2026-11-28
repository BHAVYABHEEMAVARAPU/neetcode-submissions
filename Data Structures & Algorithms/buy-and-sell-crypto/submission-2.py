class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r=0,1
        max_prof=0
        while(r<len(prices)):
            if prices[l]<prices[r]:
                curr_prof=prices[r]-prices[l]
                max_prof=max(curr_prof,max_prof)
            else:
                l=r
            
            r+=1
        return max_prof


        