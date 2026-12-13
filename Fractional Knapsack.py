
def fractional_knapsack(profit, weight, capacity):
    n = len(profit)

    items = []

    for i in range(n):
        ratio = profit[i] / weight[i]
        items.append((ratio, profit[i], weight[i]))

    # Sort according to profit/weight ratio
    items.sort(reverse=True)

    total_profit = 0

    for ratio, p, w in items:

        if capacity == 0:
            break

        if w <= capacity:
            total_profit += p
            capacity -= w

        else:
            total_profit += ratio * capacity
            capacity = 0

    return total_profit


n = int(input("Enter number of items: "))

profit = []
weight = []

for i in range(n):
    p = float(input("Enter profit: "))
    w = float(input("Enter weight: "))

    profit.append(p)
    weight.append(w)

capacity = float(input("Enter knapsack capacity: "))

result = fractional_knapsack(profit, weight, capacity)

print("Maximum Profit:", result)
