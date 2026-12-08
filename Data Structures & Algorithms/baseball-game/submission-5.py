class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        curr = 0

        for o in operations:
            if o == '+':
                a, b = stack[-1], stack[-2]
                stack.append(a+b)
                curr += a+b
            elif o == 'C':
                a = stack.pop()
                curr -= a
            elif o == 'D':
                a = stack[-1]
                stack.append(a*2)
                curr += (a*2)
            else:
                num = int(o)
                stack.append(num)
                curr += num
        return curr