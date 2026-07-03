# H2 Find first product price >= target

prices = [15000, 22000, 35000, 45000, 50000, 60000, 72000]

target = int(input("Enter minimum price: "))

low = 0
high = len(prices) - 1

answer = -1

while low <= high:

    mid = (low + high) // 2

    if prices[mid] >= target:
        answer = mid
        high = mid - 1
    else:
        low = mid + 1

if answer != -1:
    print("First product price:", prices[answer])
else:
    print("No product found.")