class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        answer = [0]* len(temperatures)
        stack = []

        for temp in range(len(temperatures)):
            while stack and temperatures[temp]>temperatures[stack[-1]]:
                popped = stack.pop()
                answer[popped]= temp - popped
            stack.append(temp)
        return answer
