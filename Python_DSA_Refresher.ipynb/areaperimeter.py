def area(side):
    return side * side

def perimeter(side):
    return side * 4

side = float(input("Enter the length of the square: "))

print(f"Area is {area(side)}")
print(f"Perimeter is {perimeter(side)}")