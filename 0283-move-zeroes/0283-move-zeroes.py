class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero_index = 0
        for i in range(0,len(nums)):
            if nums[i] != 0 :
                if i != zero_index : 
                    nums[i], nums[zero_index] = nums[zero_index], nums[i]
                zero_index += 1                 