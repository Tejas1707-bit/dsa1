class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        count=0
        for i in edges[0]:
            for j in range(len(edges)):                       
                if i in edges[j]:
                    count+=1
            
            if count==len(edges):
                return i
            else:
                count=0

                

                
        