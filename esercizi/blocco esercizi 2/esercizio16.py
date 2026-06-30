def sum(*num):
    a = 0
    for num in num:
        a= a + num
    return a

print(sum(5, 6, 7))