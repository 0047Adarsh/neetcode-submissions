class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = {}
        rev_seen = {}

        if len(s) != len(t):
            return False

        for i in range(len(s)):
            if(s[i] in seen):
                seen[s[i]] += 1
            else:
                seen[s[i]] = 1

            if(t[i] in rev_seen):
                rev_seen[t[i]] += 1
            else:
                rev_seen[t[i]] = 1
           

        if seen == rev_seen:
            return True
        else:
            return False

        