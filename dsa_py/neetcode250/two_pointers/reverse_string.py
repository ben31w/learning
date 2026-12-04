class Solution(object):
    def reverseString(self, s):
        """
        :type s: List[str]
        :rtype: None Do not return anything, modify s in-place instead.

        Two pointers, opposite direction
        home
        l  r
        eomh
         lr
        emoh
         rl
        """
        l = 0
        r = len(s) - 1
        while l < r:
            tmp = s[l]
            s[l] = s[r]
            s[r] = tmp

            l += 1
            r -= 1