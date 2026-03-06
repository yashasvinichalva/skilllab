def min_cost_assignment(cost):
    n = len(cost)
    size = 1 << n

    dp = [float('inf')] * size
    dp[0] = 0

    for mask in range(size):

        worker = bin(mask).count("1")

        for task in range(n):

            if not (mask & (1 << task)):
                new_mask = mask | (1 << task)

                dp[new_mask] = min(
                    dp[new_mask],
                    dp[mask] + cost[worker][task]
                )

    return dp[size - 1]


# Example
cost = [
    [9, 2, 7, 8],
    [6, 4, 3, 7],
    [5, 8, 1, 8],
    [7, 6, 9, 4]
]

print(min_cost_assignment(cost))