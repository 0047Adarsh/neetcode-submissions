class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        sorted_array = sorted(nums)

        max_length = 0
        curr_length = 0

        if len(nums) == 0:
            return 0

        for num in range(1, len(sorted_array)):

            prev_num = sorted_array[num - 1]
            curr_num = sorted_array[num]

            if prev_num == curr_num:
                continue
            
            if (prev_num + 1) == curr_num:
                curr_length += 1
            else:
                curr_length = 0
            
            if curr_length > max_length:
                max_length = curr_length

          
                

        return max_length + 1
            