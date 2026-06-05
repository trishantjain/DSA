'''
    [2,0,2,1,1,0]
    
    Output: [0,0,1,1,2,2]
    
    Explanation: 
    
    1. Using Dutch National Flag Alogrithn 
    2. taking 2 variables low and high to keep track of start of array and end of array
    3. taking mid variable to keep track of current value of the loop
        3.1 if mid (current value) is 0, swap it with low and inc low and mid 
        3.2 if mid (current value) is 1, just inc mid
        3.3 if mid (current value) is 2, swap it with high and dec high
'''


from ast import List


class Solution:

    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        low, mid, high = 0, 0, len(nums)-1

        while (mid <= high):
            if (nums[mid] == 0):
                nums[mid], nums[low] = nums[low], nums[mid]
                mid += 1
                low += 1
            elif (nums[mid] == 1):
                mid += 1
            elif (nums[mid] == 2):
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1
