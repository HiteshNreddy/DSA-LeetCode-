class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        st = []
        for t in tokens:
            if t not in '+-*/':
                st.append(int(t))
            else:
                b, a = st.pop(), st.pop()
                if t == '+': 
                    v = a + b
                elif t == '-':
                    v = a - b
                elif t == '*':
                    v = a * b
                else: 
                    v = int(a / b)
                st.append(v)
        return st[-1]