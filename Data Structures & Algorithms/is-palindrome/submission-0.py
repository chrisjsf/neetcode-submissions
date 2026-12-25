class Solution:
    def isPalindrome(self, s: str) -> bool:
        lower=s.lower()
        clean_text = "".join(char for char in lower if char.isalnum())
        rev=clean_text[::-1]
        if rev==clean_text:
            return True
        else:
            return False    