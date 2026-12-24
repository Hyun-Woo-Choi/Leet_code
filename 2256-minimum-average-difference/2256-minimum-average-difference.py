"""
    Intuition: 
        solving the problem by moving on to the next numbers in each 
        from minus the numbers of each index
"""

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total_num = sum(nums)

        left = 0
        min_difference = float('inf')
        answer = 0

        for idx in range(len(nums)):
            left += nums[idx] 
            avg_left = left // (idx + 1)
            total_num -= nums[idx]

            right_count = len(nums) - 1 - idx
            if right_count == 0:
                avg_right = 0
            else:
                avg_right = total_num // right_count


            if abs(avg_right - avg_left) < min_difference:
                min_difference = abs(avg_right- avg_left)
                answer = idx 
        
        return answer