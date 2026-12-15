class Solution(object):
    def isPalindrome(self, x):
        if(x>=0):
            a=str(x)
            b=a[::-1]
            return a==b
        else:
            return False