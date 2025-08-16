def sumSubarrayMaxs(arr):
    mod = 10**9+7
    n = len(arr)
    left, right = [0]*n, [0]*n
    stack = []
    for i in range(n):
        cnt = 1
        while stack and stack[-1][0] < arr[i]:
            cnt += stack.pop()[1]
        left[i] = cnt
        stack.append((arr[i], cnt))
    stack.clear()
    for i in range(n-1,-1,-1):
        cnt = 1
        while stack and stack[-1][0] <= arr[i]:
            cnt += stack.pop()[1]
        right[i] = cnt
        stack.append((arr[i], cnt))
    return sum(arr[i]*left[i]*right[i] for i in range(n))%mod


print(sumSubarrayMaxs([3,1,2,4]))  
