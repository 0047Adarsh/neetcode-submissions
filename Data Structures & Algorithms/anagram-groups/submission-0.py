class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        sorted_data = {}

        for i in strs:
            value = "".join(sorted(i))

            if(value in sorted_data):
                sorted_data[value].append(i)
            else:
                sorted_data[value] = [i]

        return(list(sorted_data.values()))