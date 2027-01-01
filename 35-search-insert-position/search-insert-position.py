class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for n in range(len(nums)):
            if nums[n]==target:
                return n
            elif target<nums[n]:
                return n
            
        if target not in nums:
                return len(nums)
    

    


        

        