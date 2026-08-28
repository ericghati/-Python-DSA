# create an empty array (list)
numbers = []

# Input 5 values
for i in range(5):
    value = float(input(f"Enter value {i + 1}: "))
    numbers.append(value)

# calculate the avrage
average = sum(numbers) / len(numbers)

# Display the average
print(f"Average = {average}")