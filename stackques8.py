class NestedIterator:
    def __init__(self, nestedList):
        self.stack = nestedList[::-1]

    def next(self):
        return self.stack.pop().getInteger()

    def hasNext(self):
        while self.stack and not self.stack[-1].isInteger():
            nested = self.stack.pop().getList()[::-1]
            self.stack.extend(nested)
        return bool(self.stack)
