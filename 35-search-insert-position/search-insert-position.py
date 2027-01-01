class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for index, num in enumerate(nums):
            print(num)
            if num >= target:
                return index
            
        return len(nums)

    


        

        