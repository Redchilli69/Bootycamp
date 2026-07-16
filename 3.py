# Program to check if a string or number is a Palindrome

def is_palindrome(data):
    # Convert to string to handle both numbers and text, and ignore casing
    clean_data = str(data).lower().replace(" ", "")
    return clean_data == clean_data[::-1]

# Test the function
user_input = input("Enter a word or number to check: ")
if is_palindrome(user_input):
    print(f"'{user_input}' is a Palindrome!")
else:
    print(f"'{user_input}' is not a Palindrome.")