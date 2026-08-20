def count_ways_to_make_change(denominations, total_amount):
    # Create a list to store the number of ways to make change for each amount
    solution = [0] * (total_amount + 1)
    # There is one way to make the amount 0, which is to use no coins
    solution[0] = 1
    
    # Iterate over each coin denomination
    for coin in denominations:
        # Update the solution list for each amount from the coin's value to the total_amount
        for amount in range(coin, total_amount + 1):
            solution[amount] += solution[amount - coin]
    
    # The last element of the solution list will contain the number of ways to make change for the total_amount
    return solution[total_amount]

# Example usage
denominations = [1, 2, 5]
total_amount = 10
print(f"The number of ways to make change for {total_amount} with denominations {denominations} is: {count_ways_to_make_change(denominations, total_amount)}")
