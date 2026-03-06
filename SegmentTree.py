class SegmentTree:

    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        self.build(arr, 0, 0, self.n - 1)

    def build(self, arr, node, start, end):
        if start == end:
            self.tree[node] = arr[start]
            return

        mid = (start + end) // 2
        left = 2 * node + 1
        right = 2 * node + 2

        self.build(arr, left, start, mid)
        self.build(arr, right, mid + 1, end)

        self.tree[node] = max(self.tree[left], self.tree[right])

    def update(self, node, start, end, idx, val):
        if start == end:
            self.tree[node] = val
            return

        mid = (start + end) // 2

        if idx <= mid:
            self.update(2 * node + 1, start, mid, idx, val)
        else:
            self.update(2 * node + 2, mid + 1, end, idx, val)

        self.tree[node] = max(self.tree[2 * node + 1], self.tree[2 * node + 2])

    def queryMax(self, node, start, end, L, R):

        if R < start or end < L:
            return float("-inf")

        if L <= start and end <= R:
            return self.tree[node]

        mid = (start + end) // 2

        left = self.queryMax(2 * node + 1, start, mid, L, R)
        right = self.queryMax(2 * node + 2, mid + 1, end, L, R)

        return max(left, right)


# Example usage
prices = [10, 20, 15, 8, 25]

st = SegmentTree(prices)

# Query max between index 1 and 3
print(st.queryMax(0, 0, len(prices)-1, 1, 3))

# Update price at index 2
st.update(0, 0, len(prices)-1, 2, 30)

# Query again
print(st.queryMax(0, 0, len(prices)-1, 1, 3))