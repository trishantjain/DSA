'''
    Input: nums = [1,0,-1,0,-2,2], target = 0
    Output: [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]

    Explanation:
    1. Sort the array
    2. Initialize first loop from 0th index of array and second loop from (i+1)th index of array
    3. Initialize two pointers p and q, where p = j+1 and q = len(array)-1
    4. If sum is less than target, increment pointer[p] by 1
    5. If sum is greater than target, increment pointer[q] by 1
    
'''


from ast import List


class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        ans = []

        for i in range(len(nums) - 1):
            # SAFETY CHECK IF CURRENT ELEMENT IS SAME AS PREVIOUS ELEMENT, THEN SKIP IT
            if i > 0 and (nums[i] == nums[i - 1]):
                continue

            for j in range(i + 1, len(nums) - 1):
                # SAFETY CHECK IF CURRENT ELEMENT IS SAME AS PREVIOUS ELEMENT, THEN SKIP IT
                if j > i+1 and nums[j] == nums[j-1]:
                    continue

                p = j + 1
                q = len(nums) - 1

                while p < q:
                    # IF SUM IS EQUAL TO TARGET
                    if (nums[i] + nums[j] + nums[p] + nums[q]) == target:
                        ans.append([nums[i], nums[j], nums[p], nums[q]])
                        p += 1
                        q -= 1

                        # IF P IS SAME AS PREVIOUS
                        while p < q and nums[p] == nums[p - 1]:
                            p += 1

                        # IF Q IS SAME AS PREVIOUS
                        while p < q and nums[q] == nums[q + 1]:
                            q -= 1

                    # IF SUM IS GREATER THAN TARGET
                    elif (nums[i] + nums[j] + nums[p] + nums[q]) > target:
                        q -= 1
                    else:
                        p += 1
        return ans
