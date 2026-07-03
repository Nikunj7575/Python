#C2  Selection Sort Example

marks = [78, 95, 67, 88, 91]

print("Original Marks:")
print(marks)

n = len(marks)

# Sort in descending order
for i in range(n):

    max_index = i

    for j in range(i + 1, n):
        if marks[j] > marks[max_index]:
            max_index = j

    # Swap
    marks[i], marks[max_index] = marks[max_index], marks[i]

print("\nStudents Ranked:")
print(marks)