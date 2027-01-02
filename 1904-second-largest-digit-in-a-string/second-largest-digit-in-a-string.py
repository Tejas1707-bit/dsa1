class Solution:
    def secondHighest(self, s: str) -> int:
        digit=set()
        for i in range(len(s)):
            if s[i].isdigit():
                digit.add(s[i])
        digit=list(digit)
        digit.sort(reverse=True)
        for n in range(len(digit)-1):
            if digit[n+1]<digit[n]:
                return int(digit[n+1])
            
        
        return -1
            
            

            

