'''def major_list():
    for el in list:
        if el >10:
            major.append(el)

list=[]
major = []
n = int(input("inserisci il tot di numeri: "))
for i in range (n):
    el = int(input("inserisci numero: "))
    list.append(el)
print(list)
major_list()
print(major)'''


list=[]
major = []
n = int(input("inserisci il tot di numeri: "))
for i in range (n):
    el = int(input("inserisci numero: "))
    list.append(el)
    if el >10:
        major.append(el)
print(list)
print(major)