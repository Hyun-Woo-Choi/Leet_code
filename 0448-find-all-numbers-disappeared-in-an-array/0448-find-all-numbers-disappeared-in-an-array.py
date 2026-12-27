class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        nums = set(nums)
        answer = [x for x in range(1,n+1)]
        for num in nums:
            answer.remove(num)
        return answer