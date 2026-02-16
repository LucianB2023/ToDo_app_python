class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        x = nums[0]
        y = nums[1]
        while x + y != target:
            y += 1

        else:
            x += 1

    print(x, "+", y)



