def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def count_trailing_zeroes(n):
    # Calculate the factorial
    fact = factorial(n)
    
    # Convert factorial to string to count trailing zeroes
    fact_str = str(fact)
    trailing_zero_count = 0
    
    # Iterate from the end of the string
    for char in reversed(fact_str):
        if (char == '0'):
            trailing_zero_count += 1
        else:
            break
    
    return trailing_zero_count

# Input from user
n = int(input("Enter a number: "))
fact = factorial(n)
print(f"{n}! = {fact}")
trailing_zeroes = count_trailing_zeroes(n)
print(f"The number of trailing zeroes in {n}! is {trailing_zeroes}")
