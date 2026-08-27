class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checkDuplicates = {}

        for i in nums:
            if i in checkDuplicates:
                return True
            checkDuplicates[i] = 1
        
        return False