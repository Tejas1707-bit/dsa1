class Solution:
    def reverse(self,x):
        a=str(x)
        a=a[::-1]
        sign=""
        if a[-1]=="-":
            sign=a[-1]
            a= a[:-1]
        res = sign + a
  
        if len(a)==10:
            if sign=="-" and a>"2147483648":
                return 0
            if sign!="-" and a>"2147483647":
                return 0
            
        
        return int(res)