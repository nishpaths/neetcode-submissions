class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        prefix = [1]*len(nums)
        suffix_product = 1
        for i in range(1,len(nums)):
            prefix[i] = prefix[i-1] * nums[i-1]
        output = prefix

        for i in range(len(nums)-1, -1, -1):
            output[i] = output[i] * suffix_product
            suffix_product = nums[i] * suffix_product
        
        return output

        
        
            