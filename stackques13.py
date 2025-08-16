def evalExpr(expr, variables):
    tokens = expr.split()
    stack = []
    for t in tokens:
        if t in variables:
            stack.append(variables[t])
        elif t in "+-*/":
            b = stack.pop(); a = stack.pop()
            if t == '+': stack.append(a+b)
            elif t == '-': stack.append(a-b)
            elif t == '*': stack.append(a*b)
            else: stack.append(int(a/b))
        else:
            stack.append(int(t))
    return stack[0]


print(evalExpr("x y + 3 *", {"x":2, "y":4})) 
