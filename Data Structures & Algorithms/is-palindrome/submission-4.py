class Solution:
    def isPalindrome(self, s: str) -> bool:
        
       #new_str = "".join(letter.lower() for letter in s if letter.isalnum())
        
       len_str = len(s)
       
       left, right = 0, len_str - 1

       while left<right:
        while left<right and not self.checkAlNum(s[left]):
            left += 1

        while left<right and not self.checkAlNum(s[right]):
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1
    
       return True

    def checkAlNum(self, letter):
        return ord('A') <= ord(letter) <= ord('Z') or ord('a') <= ord(letter) <= ord('z') or ord('0') <= ord(letter) <= ord('9')


