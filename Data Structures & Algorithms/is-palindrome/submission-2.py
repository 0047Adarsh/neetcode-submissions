class Solution:
    def isPalindrome(self, s: str) -> bool:
        
       new_str = "".join(letter.lower() for letter in s if letter.isalnum())
        
       len_str = len(new_str)
       
       left = 0
       right = len_str - 1

       while left<right:
        if new_str[left] == new_str[right]:
            left += 1
            right -= 1
        else:
            return False

       return True

