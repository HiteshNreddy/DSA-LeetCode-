class Solution:
    def trap(self, height: list[int]) -> int:
        stack = []
        layerAmt = 0

        for i in range(len(height)):
            while stack and height[i]>height[stack[-1]]:
                floor_idx = stack.pop()
                if not stack:
                    break
                left_idx = stack[-1]
                leftWall = height[left_idx]
                rightWall = height[i]
                floor = height[floor_idx]

                waterLevel = min(leftWall,rightWall)
                depth = waterLevel - floor
                width = i - left_idx -1
                layerAmt += depth*width

            stack.append(i)
        return layerAmt