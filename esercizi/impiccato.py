parola = input("Inserisci la parola da indovinare: \n").lower().strip()
if not parola.isalpha():
    print("La parola deve contenere solo lettere.")
else:
    nascosta = "*" * len(parola)
    print(nascosta)
    tentativi = 3
    while tentativi > 0:
        indovina = input("inserisci lettera: ").strip().lower()
        if indovina.isalpha() and len(indovina) == 1:
            if indovina in parola:
                for i,c in enumerate(parola):
                    if c == indovina:
                        nascosta[i] = indovina
            else:
                    tentativi = tentativi - 1
                    print(f"parola sbagliata, {tentativi} tentativi rimasti")
            print(nascosta)
            if nascosta == parola:
                print(f"complimenti, hai completato la parola! \n la parola era: {parola}")
                break
        else:
            print("La parola deve contenere solo UNA lettera.")
    print(f"tentativi esauriti, nabbo! \n la parola era {parola}")