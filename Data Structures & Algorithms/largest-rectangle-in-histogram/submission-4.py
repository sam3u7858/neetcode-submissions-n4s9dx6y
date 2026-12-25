class Solution:
    def largestRectangleArea(self, heights):
        stack = []
        max_area = 0

        # 後面補 0，確保棧裡的長條都會被計算
        for i, h in enumerate(heights + [0]):
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]

                # 彈出後，新的棧頂就是左邊第一個較矮的長條
                left = stack[-1] if stack else -1
                width = i - left - 1

                max_area = max(max_area, height * width)

            if i < len(heights):
                stack.append(i)

        return max_area


if __name__ == "__main__":
    solution = Solution()
    print(solution.largestRectangleArea([7, 1, 7, 2, 2, 4]))  # 8