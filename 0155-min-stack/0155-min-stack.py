
class MinStack:

    def __init__(self):
        self.st = []
        self.mins = []

    def push(self, val):
        self.st.append(val)

        if not self.mins or val <= self.mins[-1]:
            self.mins.append(val)
        else:
            self.mins.append(self.mins[-1])

    def pop(self):
        self.st.pop()
        self.mins.pop()

    def top(self):
        return self.st[-1]

    def getMin(self):
        return self.mins[-1]
