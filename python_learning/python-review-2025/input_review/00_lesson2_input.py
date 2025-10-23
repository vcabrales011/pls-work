# Goal: show how input works, type conversion, and basic math output.


print("Welcome! We'll do some math.\n")
#input
name= input ("whats your name")
print(f"hello, {name}!\n")
# Get two numbers from the user and ask for their name to personalize the experience
num1 =input ("Enter the first number: ")
num2 =input ("Enter the second number: ")
print(f"you entered  {num1} and {num2}.")
print( num1 + num2, "is what you get if you add them as text.")
age = 7
















# Student  notes (say out loud):

        # “input() is always text. That’s why we convert.”

        # “float() lets us do decimal math; int() is only whole numbers.”

        # “Division by zero crashes programs—so we check first.”

        # “{value:.2f} rounds to 2 decimals right in the f-string.”

# Common pitfalls to point out:

        # Forgetting to cast → "3" + "4" becomes "34" (string concatenation)

        # Using ^ for exponent (Python uses **)

        # Missing quotes around string literals

        # Forgetting the f in f-strings