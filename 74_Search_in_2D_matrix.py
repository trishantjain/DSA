'''
    Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
    Output: true
    
    Explanation:
    1. First applying Binary Search to find the middle array.
    2. if last element of middle array is less than target, updating the low pointer to mid+1
    3. if first element of middle array is greater than target, updating the high pointer to mid-1
    4. if target is in middle array, applying Binary Search to find the target in that array.
'''

from ast import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # BINARY SEARCH TO FIND THE MIDDLE ARRAY
        low = 0
        high = len(matrix) - 1

        while low <= high:
            # FINDING MIDDLE ARRAY OF MATRIX
            mid = (low + high) // 2

            # IF TARGET IS GREATER THAN LAST ELEMENT OF MID ARRAY
            if matrix[mid][-1] < target:
                low = mid + 1

            # IF TARGET IS LESS THAN LAST ELEMENT OF MID ARRAY
            elif matrix[mid][0] > target:
                high = mid - 1
            # TARGET IS IN MIDDLE ARRAY
            else:
                low = mid
                high = mid
                break

        else:
            # NO ROW CONTAINS TARGET
            return False

        # AFTER FINDING THE ARRAY THAT CONTAINS TARGET
        if low == mid:
            lowV = 0
            highV = len(matrix[low]) - 1  # LENGTH OF ARRAY OF MATRIX
            while lowV <= highV:
                midV = (lowV + highV) // 2

                if matrix[low][midV] == target:
                    return True
                elif matrix[low][midV] > target:
                    highV = midV - 1
                elif matrix[low][midV] < target:
                    lowV = midV + 1
            else:
                return False
