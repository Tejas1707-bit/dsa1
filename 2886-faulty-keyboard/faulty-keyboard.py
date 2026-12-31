class Solution:
    def finalString(self, s: str) -> str:
        string=""
        for letter in s:
            if letter =="i":
                string=string[::-1]
            else:
                string+=letter
 
        return string

        