from typing import List

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        length = len(nums1)
        nums1.extend(nums1[:m])
        nums1.extend(nums2[:n])
        for i in range(0, length):
            nums1.remove(nums1[0])
        nums1.sort()

def __main__():
    solution = Solution()
    nums1 =[1,2,3,0,0,0]
    solution.merge(nums1, 3,[2,5,6], 3)
    print(nums1)

print("hola")

__main__()
