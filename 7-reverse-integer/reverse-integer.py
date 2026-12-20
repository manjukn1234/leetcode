class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """

        INT_MAX = 2**31 - 1
        INT_MIN = -(2**31)

        rev = 0
        sign = -1 if x < 0 else 1

        x = abs(x)

        limit = INT_MAX if sign == 1 else 2**31

        while x > 0:
            digit = x % 10

            # Check overflow BEFORE updating rev
            if rev > limit // 10 or (rev == limit // 10 and digit > limit % 10):
                return 0

            rev = rev * 10 + digit

            x //= 10

        return rev * sign