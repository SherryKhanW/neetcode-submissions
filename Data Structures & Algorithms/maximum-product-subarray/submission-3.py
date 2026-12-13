class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_p = min_p = nums[0]
        max_product = max_p 

        for num in nums[1:]:
            tmp = min_p
            min_p = min(num, num*max_p, num*min_p)
            max_p = max(num, num*max_p, num*tmp)
            max_product = max(max_product, min_p, max_p)

        return max_product            