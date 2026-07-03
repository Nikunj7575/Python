
# C1 Bubble Sort Example

books = [40, 20, 50, 10, 30]

print("Original Book Weights:")
print(books)

n = len(books)

# Bubble Sort
for i in range(n):
    for j in range(0, n - i - 1):

        # Compare two adjacent books
        if books[j] > books[j + 1]:
            # Swap them
            books[j], books[j + 1] = books[j + 1], books[j]

print("\nBooks after Bubble Sort:")
print(books)