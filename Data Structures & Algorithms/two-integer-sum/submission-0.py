class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        num_arr = {}

        for i, num in enumerate(nums):
            difference = target - num

            if difference in num_arr:
                return [num_arr[difference], i]
                
            num_arr[num] = i