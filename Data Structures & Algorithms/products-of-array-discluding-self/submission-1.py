class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        import numpy as np
        n = len(nums)
        result = 1
        for i in range(n):
            for j in range(n):
                result *= nums[j]
                i=+1
                j=-1
            return result
          

