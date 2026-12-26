class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window = sum(nums[:k])   # 첫 구간의 합
        best = window

        for i in range(k, len(nums)):
            window += nums[i] - nums[i-k]   # 새 원소를 더하고, 빠지는 원소를 뺌
            best = max(best, window)

        return best / k