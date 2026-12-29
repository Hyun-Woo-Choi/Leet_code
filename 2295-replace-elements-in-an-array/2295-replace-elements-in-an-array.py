class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        
        pos = {v: i for i, v in enumerate(nums)}
        # {1 : 1, 2: 2, 3: 4, 4: 6}

        for target, val in operations:
            idx = pos.pop(target)
            
            nums[idx] = val
            pos[val] = idx
        
        return nums 