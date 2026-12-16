class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        check1={}
        check2={}
        if len(s)!=len(t):
            return False
        for i in range(len(s)):
            if s[i] in check1:
                check1[s[i]]+=1
            else:
                check1[s[i]]=1
        for i in range(len(t)):
            if t[i] not in check1:
                return False
            elif t[i] in check2:
                check2[t[i]]+=1
            else:
                check2[t[i]]=1
        return check1==check2

            
