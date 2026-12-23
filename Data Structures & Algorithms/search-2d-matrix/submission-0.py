class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # increasing order
        # 2d array of int
        # return true if target in matrix else false
        
        # brute force is traverse check
        for row in matrix:
            for num in row:
                if num == target:
                    return True

        return False