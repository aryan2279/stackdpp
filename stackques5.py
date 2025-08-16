class StockSpanner:
    def __init__(self):
        self.stack = []  

    def next(self, price: int) -> int:
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span

sp = StockSpanner()
print([sp.next(p) for p in [100,80,60,70,60,75,85]]) 
