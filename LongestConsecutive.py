from typing import List
import timeit
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        print(timeit.timeit())
        nums_list = list(set(nums))
        nums_list.sort()
        print(timeit.timeit())
        #nums_list = list(dict.fromkeys(nums)) # too slow
        previous_num = None
        max_consecutive_num = 0
        current_consecutive_num = 1
        for item in nums_list:
            if previous_num != None and previous_num + 1 == item:
                current_consecutive_num += 1
            else:
                current_consecutive_num = 1

            if current_consecutive_num > max_consecutive_num:
                max_consecutive_num = current_consecutive_num
            previous_num = item
        return max_consecutive_num


input1 = [100,4,200,1,3,2]
input2 = [0,3,7,2,5,8,4,6,0,1]
input3 = [1,0,1,2]
input4 = [1,2,6,7,8]
input5 = [1,0,1,2]

result = Solution().longestConsecutive(input1)

print(result)
