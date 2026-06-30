numbers = [-3, -1, 0, 2, 5]
positive = []
negative = []
for n in numbers:
    if n > 0:
        positive.append(n)
    else:
        negative.append(n)
print("Positive numbers:", positive)
print("Negative numbers:", negative)