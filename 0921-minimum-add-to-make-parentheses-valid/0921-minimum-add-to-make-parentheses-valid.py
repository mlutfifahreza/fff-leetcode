class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        stack = []
        for c in s:
            # empty case
            if not stack:
                stack.append(c)
                continue
            # has value
            end = stack[-1]
            if end == '(' and c == ')':
                stack.pop()
            else:
                stack.append(c)

        return len(stack)