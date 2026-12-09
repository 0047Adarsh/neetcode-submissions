class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        res = [0] * len(temperatures)
        
        stack = []

        for curr_idx, curr_value in enumerate(temperatures):

            while stack and curr_value > temperatures[stack[-1]]:

                value = stack.pop()

                res[value] = curr_idx - value

            stack.append(curr_idx)

        return res