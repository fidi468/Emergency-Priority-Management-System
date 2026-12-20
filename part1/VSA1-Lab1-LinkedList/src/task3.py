import time
class Stack:
    def __init__(self, capacity):
        self.data = [0] * capacity
        self.top = -1
        self.capacity = capacity
    def push(self, x):
        if self.top < self.capacity - 1:
            self.top += 1
            self.data[self.top] = x
    def pop(self):
        if self.top >= 0:
            x = self.data[self.top]
            self.top -= 1
            return x
        return -1
sizes = [100, 1000, 10000]

print("Emeliyyat sayi\tPush (ms)\tPop (ms)")
for n in sizes:
    s = Stack(n)
    t1 = time.perf_counter()
    for i in range(n):
        s.push(i)
    t2 = time.perf_counter()
    t3 = time.perf_counter()
    for i in range(n):
        s.pop()
    t4 = time.perf_counter()
    push_ms = (t2 - t1) * 1000
    pop_ms = (t4 - t3) * 1000
    print(f"{n}\t\t{push_ms:.4f}\t\t{pop_ms:.4f}")
