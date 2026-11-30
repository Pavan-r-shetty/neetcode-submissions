class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row, col = len(matrix), len(matrix[0])

        top, bottom = 0, row-1

        while top<=bottom:
            mid = (top+bottom)//2
            if target>matrix[mid][-1]:
                top = mid +1
            elif target<matrix[mid][0]:
                bottom = mid-1
            else:
                break
        if not top<=bottom:
            return False
        
        
        l, r = 0, col-1
        row_idx = (top + bottom)//2
        while l<=r:
            m = (l+r)//2
            if target>matrix[row_idx][m]:
                l = m+1
            elif target< matrix[row_idx][m]:
                r=m-1
            else:
                return True
        return False
