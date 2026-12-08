class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        res = set()

        for i in range(len(nums)):

            value = nums[i]
            left, right = i+1, len(nums) - 1

            while left < right:
                val = value + nums[left] + nums[right]

                if val < 0:
                    left+=1

                elif val > 0:
                    right-=1

                elif val == 0:
                    res.add((nums[left],nums[i],nums[right]))
                    left+=1
                    right-=1

        result = [list(i) for i in res]

        return result
                
