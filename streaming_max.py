from collections import deque

def streaming_max(nums, k):
    dq = deque()   # stores indices
    result = []

    for i in range(len(nums)):
        
        # Remove indices outside the window
        if dq and dq[0] <= i - k:
            dq.popleft()

        # Remove smaller elements from the back
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()

        dq.append(i)

        # Window starts producing results after k elements
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


# Example
latency_stream = [10, 5, 2, 7, 8, 7]
k = 3

print(streaming_max(latency_stream, k))
