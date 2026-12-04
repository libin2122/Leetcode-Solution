class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []  # Stores indices of bars in increasing height order
        max_area = 0
        
        # Append a 0 height bar at the end to flush all remaining bars from the stack
        for i, h in enumerate(heights + [0]):
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                # If stack is empty, the popped bar extends all the way to index 0
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, height * width)
            stack.append(i)
            
        return max_area        