squares = [x * x for x in range(1, 11)]


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

evens = [n for n in numbers if n % 2 == 0]

odds = [n for n in numbers if n % 2 != 0]

list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [item for sublist in list_of_lists for item in sublist]

print()

print(f"1. Squares of 1-10: {squares}")
print(f"2. Even numbers from list: {evens}")
print(f"3. Odds number from list: {odds}")
print(f"4. Flattened list: {flattened}")

print()
