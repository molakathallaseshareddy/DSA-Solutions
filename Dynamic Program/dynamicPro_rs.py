# reverse string using dynamic programming
def reverse_string(s):
    n = len(s)
    dp = [''] * (n + 1)

    for i in range(n):
        dp[i + 1] = s[i] + dp[i]

    return dp[n]   
if __name__ == "__main__":
    print(reverse_string("hello"))