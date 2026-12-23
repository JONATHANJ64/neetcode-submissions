class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # increasing order
        # 2d array of int
        # return true if target in matrix else false
        
        # brute force is traverse check Time complexity: O(n×m)
        # for row in matrix:
        #     for num in row:
        #         if num == target:
        #             return True

        # return False

        # O(m log( n)) requires binary search
        # start, end = matrix[0], matrix[-1]
        # row = []
        # # find row 
        # for row in matrix:
        #     l, r = 0, len(row) - 1
        #     while l <= r:
        #         mid = (l + r) // 2
        #         if row[mid] == target:
        #             return True
        #         elif row[mid] < target:
        #             l = mid + 1
        #         else:
        #             r = mid - 1
        # return False

        # O(log(m * n))
        if not matrix or not matrix[0]:
            return False
        rows, cols = len(matrix), len(matrix[0])
        l, r = 0, (rows * cols) - 1
        while l <= r:
            mid = (l + r) // 2
            # Convert 1D index to 2D coordinatex            
            mid_val = matrix[mid // cols][mid % cols]
            if mid_val == target:
                return True
            elif mid_val < target:
                l = mid + 1
            else:
                r = mid - 1
        return False
