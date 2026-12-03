
class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:

        stack = []
        mp = {}

        for num in nums2:

            while stack and num > stack[-1]:
                smaller = stack.pop()
                mp[smaller] = num

            stack.append(num)

        while stack:
            mp[stack.pop()] = -1

        return [mp[num] for num in nums1]
