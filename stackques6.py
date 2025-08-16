def find132pattern(nums):
    stack, third = [], float('-inf')
    for n in reversed(nums):
        if n < third:
            return True
        while stack and stack[-1] < n:
            third = stack.pop()
        stack.append(n)
    return False

print(find132pattern([3,1,4,2]))  
