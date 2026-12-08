class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        left, right = 0, len(numbers) - 1

        while left<right:
            value = numbers[left] + numbers[right]
            if target > value:
                left+=1
            elif target < value:
                right-=1
            elif target == value:
                if left == right:
                    left+=1
                return [left+1, right+1]
