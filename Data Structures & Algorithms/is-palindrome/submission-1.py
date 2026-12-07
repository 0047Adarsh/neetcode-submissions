class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        new_str = s.lower()

        string = "".join(letter for letter in new_str if letter.isalnum())

        return string == string[::-1]
        