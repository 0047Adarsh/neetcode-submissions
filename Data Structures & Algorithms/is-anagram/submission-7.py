class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        anagram_1 = {}

        for i in s:
            if i in anagram_1:
                anagram_1[i] += 1
            else:
                anagram_1[i] = 0
        

        anagram_2 = {}

        for i in t:
            if i in anagram_2:
                anagram_2[i] += 1
            else:
                anagram_2[i] = 0

        if anagram_1 == anagram_2:
            return True
        return False