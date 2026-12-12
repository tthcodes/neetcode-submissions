class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        '''
        # els in rows in matrix sorted in increasing order
        # each el is a new row of matrix
        # rows are also ordered in increasing order

        return type: bool, true if target exists within matrix, false otherwise 
        # solution in log(m x n) time. 

        sol ----

        compare the target to each rows end/begin. if target belongs within a range of that row,
        we'll target that row, if it doesn't exist in that row, we'll return false

        for both the row and column search, we can do a binary search on each

        top, bot indices, and get a middle row. if that middle row's first index el > target, go up,
        if first el <= and last el <= target, we search that row, otherwise go down 

        once the row is found we do binary in that row and if it stops then we return false
        '''

        top, bot = 0, len(matrix) - 1
        
        while top <= bot:
            m = (top + bot) // 2
            if target < matrix[m][0]:
                bot = m - 1
            elif target > matrix[m][-1]:
                top = m + 1
            else:
                break

        
        # at this point top and bottom's m should be at the row we want to search OR have crossed
        if bot < top:
            return False
        
        row = (top + bot) // 2

        print(f'row: {row}')

        l, r = 0, len(matrix[0]) - 1

        while l <= r:
            m = (l + r) // 2
            print(f'l {l},m {m},r {r}, mval {matrix[row][m]}')
            if matrix[row][m] == target:
                return True
            
            elif matrix[row][m] > target:
                r = m - 1
            
            else:
                l = m + 1
        
        return False

