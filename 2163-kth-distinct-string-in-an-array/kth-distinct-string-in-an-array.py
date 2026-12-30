class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dict1={}
        count=0
        for i in arr:
            if i in dict1:
                dict1[i]+=1
            else:
                dict1[i]=1
        for n in arr:
            if dict1[n]==1:
                count+=1

                if count==k:
                    return n
        return ""
            
        
        
        
        

        