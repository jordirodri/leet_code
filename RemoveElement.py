from typing import List

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
       result = len(nums) - nums.count(val)
       indexes_to_remove = []
       for i in range(0, result):
           if nums[i] == val:
               nums.pop(i)
               indexes_to_remove.append(i)

       #print(indexes_to_remove)
       for i in range(0, len(indexes_to_remove)):
           nums[indexes_to_remove[i]] = 69

       nums.remove(69)
       print(nums)
       return result





nums = [3,2,2,3]
val = 3

nums = [0,1,2,2,3,0,4,2]
val = 2

solution = Solution()

print(solution.removeElement(nums = nums, val= val))