class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        data = {}

        for num in range(len(nums)):
            diff = target - nums[num]
            if diff in data:
                return [data[diff],num]
            data[nums[num]] = num

        
       