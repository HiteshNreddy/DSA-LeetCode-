class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        stack = []
        j = 0
        for x in pushed:
            stack.append(x)
            while stack and j < len(popped) and popped[j] == stack[-1]:
                j += 1
                stack.pop()
        return j == len(popped)