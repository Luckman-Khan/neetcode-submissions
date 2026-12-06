class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        stack = []
        area = 0
        for i,height in enumerate(heights):
            start=i
            while stack and stack[-1][1]>height:

                index,poped_height = stack.pop()
                area = max(area,poped_height*(i-index))
                start = index 
            stack.append([start,height])

        for i,height in stack:

            area = max(area,(len(heights)-i)*height)
        
        return area