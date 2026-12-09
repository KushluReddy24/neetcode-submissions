class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.upper()
        l=[]
        for i in s:
            if i.isalpha() or i.isnumeric():
                l.append(i)
        return l[::-1]==l
        