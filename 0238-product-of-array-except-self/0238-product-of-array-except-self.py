class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        temp_left = nums[0]
        left_list = [temp_left]
        temp_right = nums[-1]
        right_list = [temp_right]

        for num in nums[1:]:
            temp_left *= num
            left_list.append(temp_left)
        for num in nums[-2::-1]:
            temp_right *= num
            right_list.append(temp_right)
        right_list.reverse()

        answer = []
        for idx in range(len(nums)):
            if idx == 0:
                answer.append(right_list[idx + 1])
            elif idx == len(nums) - 1:
                answer.append(left_list[idx - 1])
            else:
                answer.append(left_list[idx - 1] * right_list[idx + 1])
        return answer