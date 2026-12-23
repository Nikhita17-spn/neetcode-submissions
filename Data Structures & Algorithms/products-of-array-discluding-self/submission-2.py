class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        import numpy as np
        n = len(nums)
        left_array=[]
        product = 1
        for i in range(n):
            left_array.append(product)
            product *= nums[i]
       
        right_array = []
        prod = 1
        for i in range(n-1,-1,-1):
            right_array.append(prod)
            prod *= nums[i]
        right_array = right_array[::-1]
        
        a = np.array(left_array)
        b = np.array(right_array)
        k = a*b
        return list(k)


