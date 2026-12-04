class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #brute force

        product = 1
        zero_count = 0

        new_list = []

        # if nums == [0] * len(nums):
        #     return nums

       
        for num in nums:
            if num!= 0:
                product *= num
            else:
                zero_count += 1

        if zero_count >= 2:
            return [0] * len(nums)


        for num in nums:
            if zero_count == 1:
                if num != 0:
                    new_list.append(0)
                else:
                    new_list.append(product)

            else:
                new_list.append(product//num)

        return new_list