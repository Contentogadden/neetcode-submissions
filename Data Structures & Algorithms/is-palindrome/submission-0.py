class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        meta = ''
        for i in s:
            if i.isalnum():
                meta += i

        checker = True
        for i in range(len(meta)):
            if checker == True:
                if meta[i] == meta[len(meta) - 1 - i]:
                    pass
                else:
                    checker = False
            else:
                break
        return checker