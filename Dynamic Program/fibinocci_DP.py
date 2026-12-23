# This function calculates the nth Fibonacci number using dynamic programming with memoization. It checks if the value has already been computed and stored in the `memo` dictionary to avoid redundant calculations. If not, it computes the value recursively and stores it in `memo` for future reference. The base cases are defined for n = 0 and n = 1. Finally, it prints the 5th Fibonacci number, which is 5.

def fibonacci(n, memo={}):
    if n <= 1:
        return n

    if n in memo:
        return memo[n]

    memo[n] = fibonacci(n-1, memo) + fibonacci(n-2, memo)

    return memo[n]

print(fibonacci(5))