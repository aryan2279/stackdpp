def largestRectangleSkyline(buildings):
    heights = []
    for l,r,h in buildings:
        heights.append((l,h))
        heights.append((r,0))
    heights.sort()
    stack, max_area = [], 0
    for x,h in heights:
        while stack and stack[-1][1] > h:
            _, height = stack.pop()
            width = x - (stack[-1][0] if stack else 0)
            max_area = max(max_area, height*width)
        stack.append((x,h))
    return max_area

print(largestRectangleSkyline([[2,9,10],[3,7,15],[5,12,12]]))  
