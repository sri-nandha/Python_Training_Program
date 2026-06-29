from typing import List

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0

        for i in range(len(nums)):
            if i > farthest:
                return False

            if i + nums[i] > farthest:
                farthest = i + nums[i]

        return True
    nums=[2,3,1,1,0,0,1]
    print(canJump(" ",nums))