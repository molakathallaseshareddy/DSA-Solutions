# def fibonacci(n):
#     dp = [0] * (n + 1)

#     if n >= 1:
#         dp[1] = 1

#     for i in range(2, n + 1):
#         dp[i] = dp[i-1] + dp[i-2]

#     return dp[n]

# print(fibonacci(5))

# # reverse string using dynamic programming
# def reverse_string(s):
#     n = len(s)
#     dp = [''] * (n + 1)

#     for i in range(n):
#         dp[i + 1] = s[i] + dp[i]

#     return dp[n]   
# if __name__ == "__main__":
#     print(reverse_string("hello"))

# This code snippet contains two functions that demonstrate dynamic programming techniques.
def dynamic_programming_examples():
    # Fibonacci sequence calculation using dynamic programming
    def fibonacci(n):
        dp = [0] * (n + 1)

        if n >= 1:
            dp[1] = 1

        for i in range(2, n + 1):
            dp[i] = dp[i-1] + dp[i-2]

        return dp[n]

    print(fibonacci(5))  # Output: 5

    # Reverse string using dynamic programming
    def reverse_string(s):
        n = len(s)
        dp = [''] * (n + 1)

        for i in range(n):
            dp[i + 1] = s[i] + dp[i]

        return dp[n]

    print(reverse_string("hello"))  # Output: "olleh"