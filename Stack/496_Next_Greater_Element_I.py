class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        mapping = {}

        for i in range(len(nums2)-1, -1, -1):
            current = nums2[i]

            while stack and stack[-1] <= current:
                stack.pop()

            if stack:
                answer = stack[-1]
            else:
                answer = -1

            mapping[current] = answer
            stack.append(current)

        result = []

        for num in nums1:
            result.append(mapping[num])

        return result
