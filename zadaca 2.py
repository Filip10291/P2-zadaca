#Koristeći listu imena iz prethodnog zadatka svakom studentu generirati nasumičnu ocjenu od 1 do 5. 
#Prebrojati u rječnik koliko ima kojih ocjena.
#Izračunati postotak prolaznosti. (sve ocjene veće od 1)


import random

imena = ['Ivan', 'Antonio', 'Antonija', 'Anto', 'Marijan', 'Zvjezdan', 'Ivan', 'Mihaela', 'Ružica', 'Dorijan', 'Petra', 'Matej', 'Filip', 'Magdalena', 'Mate', 'Iva', 'Danis', 'Josip', 'Nebojša', 'Ante', 'Luka', 'Ante', 'Lorena', 'Ivan', 'Nikola', 'Ivan', 'Helena', 'Ivan', 'Gabrijela', 'Andrija', 'Regina', 'Petar', 'Dino', 'Marija', 'Semir', 'Gabriela', 'Borna', 'Filip', 'Krešimir', 'Ivana', 'Gabrijel', 'Vinko', 'Vinko', 'Romana', 'Viktorija', 'Mija', 'Matej', 'Vinko', 'Luka', 'Antea', 'Ivan', 'Ivan', 'Luka', 'Daniel', 'Nikola', 'Marko']

studenti = {ime: random.randint(1, 5)
            for ime in imena}

print("Studenti i njihove ocjene:")
for ime, ocjena in studenti.items():
    print(ime , " - " , ocjena)

brojac_ocjena = {}
for ocjena in studenti.values():
    brojac_ocjena[ocjena] = brojac_ocjena.get(ocjena, 0) + 1

print("Broj po ocjenama:", brojac_ocjena)

ukupno = len(studenti)
polozili = sum(1 for ocjena in studenti.values() if ocjena > 1)
postotak = (polozili / ukupno) * 100

print("Postotak prolaznosti:", round(postotak, 2), "%")

lista_ocjena = list(studenti.values())

print("Lista ocjena: ", lista_ocjena)
