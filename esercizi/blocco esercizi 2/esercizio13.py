def passOrNot(voto:int):
    if voto >= 6:
        return True
    else:
        return False
    
voto = int(input("inserisci voto: "))
if (voto >= 0 and voto <= 10):
    if (passOrNot(voto) == True):
        print("complimenti sei passato(di moda)")
    else:
        print("tu non puoi passare")
else:
    print("voto impossibile")