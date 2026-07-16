# Program to check if a number is Even or Odd

def check_even_odd(number):
    if number % 2 == 0:
        return f"{number} is Even"
    else:
        return f"{number} is Odd"

# Test the function
num = int(input("Enter a number: "))
print(check_even_odd(num))