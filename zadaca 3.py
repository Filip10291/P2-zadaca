ime_korisnika = input("Unesite svoje ime: ")

def pozdrav(ime_korisnika):
    return "Pozdrav " + ime_korisnika + "!"

dobrodoslica = lambda ime_korisnika: "Dobrodošao " + ime_korisnika + "!"

def ispisi(akcija):
    print(akcija(ime_korisnika))

ispisi(pozdrav)
ispisi(dobrodoslica)
