class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=[w for w in s if (w.isalpha() or w.isdigit())] 
        s=''.join(s)
        return s.lower() == s[::-1].lower()

        