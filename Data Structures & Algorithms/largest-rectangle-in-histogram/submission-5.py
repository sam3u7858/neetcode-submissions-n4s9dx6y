class Solution:
    def largestRectangleArea(self, heights):
        heights.append(0)          # 原地補哨兵，不複製整個陣列
        stack = [-1]               # heights[-1] 就是剛補的 0，永遠不會被彈出
        best = 0
        pop = stack.pop
        push = stack.append

        for i, h in enumerate(heights):
            while heights[stack[-1]] > h:
                area = heights[pop()] * (i - stack[-1] - 1)
                if area > best:
                    best = area
            push(i)

        heights.pop()              # 還原輸入
        return best