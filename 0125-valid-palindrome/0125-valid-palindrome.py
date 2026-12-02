class Solution:
    def isPalindrome(self, s: str) -> bool:
        alnum_str=""
        for i in s:
            if i.isalnum():
                alnum_str+=i.lower()
        return alnum_str == alnum_str[::-1]
        