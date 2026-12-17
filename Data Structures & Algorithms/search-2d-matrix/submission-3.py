class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        row = len(matrix)
        col = len(matrix[0])
        right = ( row * col ) - 1

        mid = (right - left)  // 2

        while (right - left >= 0):
            index = matrix[( mid // col )][ mid % col]  
            if index == target:
                return True
            elif index < target:
                left = mid + 1
            else:
                right = mid - 1
            mid = left + ((right - left) // 2)
        return False