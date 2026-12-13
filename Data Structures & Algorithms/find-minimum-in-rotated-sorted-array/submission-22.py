class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        res = nums[0]

        while l <= r:
            m = (l + r) // 2


            # find sorted side 
            if nums[l] <= nums[m]: # if left side of m sorted, compare left to res, go right

                res = min(res, nums[l])

                l = m + 1
            
            else: # else if left side is the unordered side, take min of mid and go left
                
                res = min(res, nums[m])

                r = m - 1
        
        return res 
