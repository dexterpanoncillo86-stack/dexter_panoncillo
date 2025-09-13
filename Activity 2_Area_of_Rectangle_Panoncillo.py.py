def rectangle(length, width):
    """Calculate and return the area of a rectangle."""
    return length * width

# Example usage
l = float(input("Enter the length of the rectangle: "))
w = float(input("Enter the width of the rectangle: "))

area = rectangle(l, w)
print(f"The area of the rectangle is: {area}")