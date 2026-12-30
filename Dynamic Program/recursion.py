# recursion.py provides a simple example of recursion in Python. Recursion is a programming technique where a function calls itself in order to solve a problem. This can be useful for problems that can be broken down into smaller, similar subproblems.

def factorial(n):
    # Base case: if n is 0 or 1, return 1
    if n == 0 or n == 1:
        return 1
    else:
        # Recursive case: n * factorial of (n-1)
        return n * factorial(n - 1)

# palindrome function checks if a given string is a palindrome using recursion
def is_palindrome(s):
    # Base case: if the string is empty or has one character, it's a palindrome
    if len(s) <= 1:
        return True
    else:
        # Check if the first and last characters are the same
        if s[0] == s[-1]:
            # Recursive case: check the substring without the first and last characters
            return is_palindrome(s[1:-1])
        else:
            return False
if __name__ == "__main__":
    # Test the factorial function
    print("Factorial of 5:", factorial(5))  # Output: 120

    # Test the is_palindrome function
    test_string = "racecar"
    print(f"Is '{test_string}' a palindrome?", is_palindrome(test_string))  # Output: True

    test_string = "hello"
    print(f"Is '{test_string}' a palindrome?", is_palindrome(test_string))  # Output: False

# fibonacci function calculates the nth Fibonacci number using recursion
def fibonacci(n):
    # Base case: if n is 0 or 1, return n
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        # Recursive case: sum of the two preceding numbers
        return fibonacci(n - 1) + fibonacci(n - 2)