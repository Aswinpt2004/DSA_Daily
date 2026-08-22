class Solution:
    def checkDivisibility(self, n: int) -> bool:
        digit_sum = 0
        digit_product = 1

        temp = n

        while temp > 0:
            digit = temp % 10

            digit_sum += digit
            digit_product *= digit

            temp //= 10

        total = digit_sum + digit_product

        return n % total == 0
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna