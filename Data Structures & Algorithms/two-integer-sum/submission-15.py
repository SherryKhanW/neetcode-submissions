class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = defaultdict(int)

        for index, num in enumerate(nums):
            remaining = target - num 
            if remaining in seen:
                return [seen[remaining], index]
            
            seen[num] = index
        