class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        new_dict = {}
        for i,n in enumerate(nums):
            diff = target - n

            if diff in new_dict:
                return [new_dict[diff], i]
            new_dict[n] = i