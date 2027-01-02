class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        index=[]
        for i , value in enumerate(number):
            if value==digit:
                index.append(i)
            
        values=[]

        for i in index:
            new=list(number)
            new.pop(i)
            values.append(int("".join(new)))
        
        return str(max(values))


                

        




        