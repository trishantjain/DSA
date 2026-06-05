'''
    [1,8,6,2,5,4,8,3,7]
    
    Output: 49
    
    Explanation: 
    
    1. calculate the width between two indexes
    2. calculate area by taking minimum value between two values
    3. Now, to keep area maximum, we move towards the maximum height. 
        3.1 for that, we check which value is greater and move from the opposite end 
'''


from ast import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        # STARTING LEFT AND RIGHT POINTERS
        startIndex = 0
        endIndex = len(height) - 1
        
        # STORING MAX AREA
        maxA = 0

        while startIndex < endIndex:
            # CALCULATING BASE AND AREA
            base = endIndex - startIndex
            area = base * min(height[startIndex], height[endIndex])

            if area > maxA:
                maxA = area

            # CHECKING MAX SIDE AND MOVING TOWARDS IT
            if(height[startIndex] > height[endIndex]):
                endIndex -= 1
            else: 
                startIndex += 1

        return maxA
