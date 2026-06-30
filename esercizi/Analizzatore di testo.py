
string = input("inserisci testo: \n")
string.split()
vocali = string.count("a") + string.count("A") + string.count("e") + string.count("E") + string.count("i") + string.count("I") + string.count("o") + string.count("O") + string.count("u") + string.count("U")
spaces=string.count(" ")
consonanti = len(string) - vocali - spaces
maiuscole = sum(1 for c in string if c.isupper())
special = sum(1 for c in string if not c.isalnum() and not c.isspace())
print(f"il numero di parole è : {len(string.split())}")
print(f"il numero di vocali è: {vocali}")
print(f"il numero di consonanti è: {consonanti}")
print(f"il numero di lettere maiuscole è: {maiuscole}")
print(f"il numero di spazi è: {spaces}")
print(f"il numero di caratteri speciali è: {special}")