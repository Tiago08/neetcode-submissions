class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        my_dict = {}
        for i,v in enumerate(nums):
            rest = target - v
            if rest in my_dict:
                return [my_dict[rest], i]
            my_dict[v] = i