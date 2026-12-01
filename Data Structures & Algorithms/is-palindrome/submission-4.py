class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = [c.lower() for c in s if c.isalnum()]
        head = 0
        tail = len(s) - 1
        while head < tail:
            if s[head] != s[tail]:
                return False
            head += 1
            tail -= 1
        return True