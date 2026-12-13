from collections import deque

class MyStack:

    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        # 1. Add the new element to the empty helper queue
        self.q2.append(x)
        
        # 2. Move all existing elements from q1 behind the new element in q2
        while self.q1:
            self.q2.append(self.q1.popleft())
            
        # 3. Swap the names so q1 always holds the stack in LIFO order
        self.q1, self.q2 = self.q2, self.q1

    def pop(self) -> int:
        return self.q1.popleft()

    def top(self) -> int:
        return self.q1[0]

    def empty(self) -> bool:
        return not self.q1



# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()