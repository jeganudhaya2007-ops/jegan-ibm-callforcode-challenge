"""IBM Week 1: Five Beginner Programming & Logic Exercises."""

# Exercise 1: Variables and Arithmetic
a, b = 12, 5
print(f"Ex 1 - Sum: {a + b}, Difference: {a - b}, Product: {a * b}")

# Exercise 2: Even or Odd Check using Modulo (%)
num = 17
if num % 2 == 0:
    print(f"Ex 2 - {num} is Even")
else:
    print(f"Ex 2 - {num} is Odd")

# Exercise 3: Assignment (=) vs Comparison (==)
expected_code = 200
actual_code = 200
print(f"Ex 3 - Status codes match: {actual_code == expected_code}")

# Exercise 4: Reusable Function
def greet_student(name, domain):
    """Return a simple greeting message."""
    return f"Hello {name}, welcome to {domain}!"

print("Ex 4 -", greet_student("Jegan", "IBM Call for Code"))

# Exercise 5: Loop Accumulation
total = 0
for i in range(1, 6):
    total += i
print(f"Ex 5 - Sum of 1 to 5 is {total}")
