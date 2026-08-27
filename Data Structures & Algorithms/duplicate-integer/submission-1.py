class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checkDuplicate = []

        for i in nums:
            if i in checkDuplicate:
                return True

            checkDuplicate.append(i)
        
        return False