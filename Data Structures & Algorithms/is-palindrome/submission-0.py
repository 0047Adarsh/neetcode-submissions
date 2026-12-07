class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        new_str = s.lower()

        string = "".join(letter for letter in new_str if letter.isalnum())

        if string == string[::-1]:
            return True
        
        return False