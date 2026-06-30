numbers =[1,2,3,4,5,6,7,8,9,10]
even = list(filter(lambda x: x%2==0, numbers))
squared = list(map(lambda x: x*x, even))
print(numbers)
print(even)
print(squared)