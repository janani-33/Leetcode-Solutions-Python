class Solution:
    def isPalindrome(self, x: int) -> bool:
        x=str(x)
        rev_str=x[::-1]
        return x==rev_str