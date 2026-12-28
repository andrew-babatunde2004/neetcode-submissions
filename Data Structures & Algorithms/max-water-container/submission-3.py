class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left = 0
        right = len(heights) - 1


        maxArea = 0


        while left < right:
            width = right - left
            

            maxArea = max(maxArea, width * min(heights[right], heights[left]));


            if heights[left] <= heights[right]:
                left += 1

            else:
                right -= 1



        return maxArea