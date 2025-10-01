import timeit

def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            amount -= count * coin
            result[coin] = count
    return result

def find_min_coins(amount):
    coins = [1, 2, 5, 10, 25, 50]
    # min_coins[i] will be storing the minimum number of coins required for i amount.
    min_coins = [0] + [float('inf')] * amount
    # coin_used[i] will store the last coin used to make amount i
    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and min_coins[i - coin] + 1 < min_coins[i]:
                min_coins[i] = min_coins[i - coin] + 1
                coin_used[i] = coin

    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = coin_used[current_amount]
        if coin in result:
            result[coin] += 1
        else:
            result[coin] = 1
        current_amount -= coin
        
    return result

if __name__ == '__main__':
    amount = 113
    
    print(f"Greedy algorithm for {amount}:")
    greedy_result = find_coins_greedy(amount)
    print(greedy_result)
    
    print(f"Dynamic programming for {amount}:")
    dp_result = find_min_coins(amount)
    print(dp_result)

    amount_large = 123456
    
    greedy_time = timeit.timeit(lambda: find_coins_greedy(amount_large), number=100)
    dp_time = timeit.timeit(lambda: find_min_coins(amount_large), number=100)
    
    print(f"\nTime comparison for amount = {amount_large} (100 runs):")
    print(f"Greedy algorithm time: {greedy_time:.6f} seconds")
    print(f"Dynamic programming time: {dp_time:.6f} seconds")

    amount_edge = 98
    print(f"\nGreedy algorithm for {amount_edge}:")
    print(find_coins_greedy(amount_edge))
    print(f"Dynamic programming for {amount_edge}:")
    print(find_min_coins(amount_edge))
