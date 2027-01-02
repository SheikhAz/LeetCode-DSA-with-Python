class RecentCounter:

    def __init__(self):
        self.a = deque()
    def ping(self, t: int) -> int:
        self.a.append(t)

        while self.a and self.a[0] < t - 3000:
            self.a.popleft()

        return len(self.a)