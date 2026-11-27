class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # if it's regularly ordered, binary search 
        # check if it's already ordered, if not we want to bisect and find which
        # side is ordered, which is unordered
        # then we want to see if the target is within the bounds of the ordered side
        # if it isn't, check the unordered side. but ONLY AFTER declaring l,r and 
        # beginning the loop
        l, r = 0, len(nums) - 1
        
        
        while l <= r:

            m = (l + r) // 2

            if nums[m] == target:
                return m
            
            # now we can check what side is ordered. 
            if nums[l] <= nums[m]: # if left side is ordered or regular order
                if target >= nums[l] and target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            
            else: # if right side is ordered
                if target > nums[m] and target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1
        
        return -1 
            





