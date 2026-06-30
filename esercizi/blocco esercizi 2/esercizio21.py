def recursiveSum(num):
    if num==0:
        return 0
    else:
        return num + recursiveSum(num-1)
    
n = int(input("inserisci numero: "))
print(recursiveSum(n))