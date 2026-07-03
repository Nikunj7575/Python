# C4 Binary Search Example

words = ["Apple", "Ball", "Cat", "Dog", "Elephant", "Fish", "Monkey", "Tiger"]

target = input("Enter word to search: ")

low = 0
high = len(words) - 1

found = False

while low <= high:

    mid = (low + high) // 2

    if words[mid] == target:
        found = True
        break

    elif words[mid] < target:
        low = mid + 1

    else:
        high = mid - 1

if found:
    print(target, "Found.")
else:
    print(target, "Not Found.")