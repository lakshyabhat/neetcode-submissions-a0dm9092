class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_index = {}
        for i,num in enumerate(nums):
            if target - num in num_index:
                return [num_index[target - num],i]
            num_index[num] = i
        return