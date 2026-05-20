original = [1, 2, 3, 4, 5, 6, 7, 8]
even = []
odd = []
new = []
for num in original:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
new = even + odd
print(new)