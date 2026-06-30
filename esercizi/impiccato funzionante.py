parola = input("Inserisci la parola da indovinare: \n").lower().strip()
if not parola.isalpha():
    print("La parola deve contenere solo lettere.")
else:
    # Trasformiamo la parola nascosta in una lista per poterla modificare
    nascosta = ["*"] * len(parola)
    print("".join(nascosta))    
    tentativi = 6  # Ho alzato un po' i tentativi per pietà! ;)
    while tentativi > 0:
        indovina = input("Inserisci lettera: ").lower().strip()
        if indovina.isalpha() and len(indovina) == 1:
            if indovina in parola:
                # Se la lettera è giusta, aggiorniamo tutte le posizioni
                for i, c in enumerate(parola):
                    if c == indovina:
                        nascosta[i] = indovina
                print("Ottimo!")
            else:
                # Sottraiamo il tentativo SOLO se la lettera non è presente affatto
                tentativi -= 1
                print(f"Sbagliato! Ti restano {tentativi} tentativi.")
            # Mostriamo lo stato attuale della parola
            parola_attuale = "".join(nascosta)
            print(parola_attuale)
            if parola_attuale == parola:
                print(f"Complimenti, hai completato la parola! Era: {parola}")
                break
        else:
            print("Devi inserire solo UNA lettera valida.")
    if tentativi == 0:
        print(f"Tentativi esauriti, nabbo! La parola era: {parola}")