# recursion.py provides a simple example of recursion in Python. Recursion is a programming technique where a function calls itself in order to solve a problem. This can be useful for problems that can be broken down into smaller, similar subproblems.

def factorial(n):
    # Base case: if n is 0 or 1, return 1
    if n == 0 or n == 1:
        return 1
    else:
        # Recursive case: n * factorial of (n-1)
        return n * factorial(n - 1)
    