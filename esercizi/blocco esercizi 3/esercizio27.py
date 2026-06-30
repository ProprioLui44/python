def even_list():
    for el in list:
        if el % 2 == 0:
            even.append(el)

list=[]
even = []
n = int(input("inserisci il tot di numeri: "))
for i in range (n):
    el = int(input("inserisci numero: "))
    list.append(el)
print(list)
even_list()
print(even)