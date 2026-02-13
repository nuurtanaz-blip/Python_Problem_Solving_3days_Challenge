# Take name as input
name = input("Enter your name: ")

# Find the middle index
mid = len(name) // 2

# Split into two halves
first_half = name[:mid]
second_half = name[mid:]

# Reverse each half
first_half_reversed = first_half[::-1]
second_half_reversed = second_half[::-1]

# Join them together
result = first_half_reversed + second_half_reversed

# Print result
print("Result after splitting, reversing and joining:", result)