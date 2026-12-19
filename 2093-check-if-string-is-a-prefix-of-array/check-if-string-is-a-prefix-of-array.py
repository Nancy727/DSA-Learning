class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n=len(s)
        prefix=""
        for i in words:
            prefix+=i
            if prefix==s:
                return True
            if len(prefix)>n:
                return False
        return False


