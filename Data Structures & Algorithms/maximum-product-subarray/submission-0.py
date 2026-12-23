class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        currMax = nums[0]
        currMin = nums[0]
        maxProduct = nums[0]
        for x in range(1, len(nums)):
            temp = currMax
            currMax = max(nums[x], currMax * nums[x], currMin * nums[x])
            currMin = min(nums[x], temp * nums[x], currMin * nums[x])
            maxProduct = max(maxProduct, currMax)
        
        return maxProduct