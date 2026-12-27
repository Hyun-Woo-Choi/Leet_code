class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        
        answer = 0
        answer_list = []
        for num in nums:
            answer += num
            answer_list.append(answer)

        return answer_list 