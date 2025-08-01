# Function to calculate the area of a rectangle
def calculate_area(length, width=10):
    return length * width

# Test the function with both arguments
area1 = calculate_area(5, 4)
print("Area with both length and width:", area1)

# Test the function with only the length argument (uses default width=10)
area2 = calculate_area(7)
print("Area with only length (default width):", area2)
