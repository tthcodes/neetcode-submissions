class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # k = eating rate, can eat k bananas from that pile per hour
        # h = number of hours you have to eat 
        # use binary search to keep re-setting k to find the min K
        # use a helper function that calculates and determines if a k will work within h hours
        def canFinish(k):
            # calculate how many H is needed to finish piles
            curH = 0
            for p in piles:
                # forgetting how to round UP 
                curH += math.ceil(p / k)
            return False if curH > h else True
        
        res = max(piles)

        l, r = 1, res

        while l <= r:
            k = (l + r) // 2
            if canFinish(k):
                r = k - 1
                res = min(k, res)
            else:
                l = k + 1
        
        return res
