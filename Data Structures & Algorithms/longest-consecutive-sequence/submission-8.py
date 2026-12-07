class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        num_set = set(nums)

        if len(nums) == 0:
            return 0

        max_length = 1
        curr_length = 1

        for num in num_set:
            if num - 1 in num_set:
                continue
            
            while num + 1 in num_set:
                curr_length += 1
                num = num + 1
            
            if max_length < curr_length:
                max_length = curr_length
            curr_length = 1

        return max_length
