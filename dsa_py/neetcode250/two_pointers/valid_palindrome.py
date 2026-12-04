class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool

        Two pointers, opposite direction
        """
        s = s.lower()  # O(N) time

        l = 0
        r = len(s) - 1

        while l < r:  # O(N) time
            while not s[l].isalnum() and l < r:
                l += 1
            while not s[r].isalnum() and l < r:
                r -= 1
            
            if s[l] != s[r]:
                return False

            l += 1
            r -= 1

        return True