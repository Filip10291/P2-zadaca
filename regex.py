import re
unos = input("Unesi e-mail adresu: ")

regex = "[a-zA-Z]+[a-zA-Z]+@fpmoz.sum.ba$"

rezultat = re.fullmatch(regex , unos)
print(rezultat)

unos_eduid = input("Unesi EduId:")
drugi_regex = "^[a-zA-Z][a-zA-Z]+[0-9]*@sum.ba$"
rezultat_rgx = re.fullmatch(rezultat_rgx, unos_eduid)

print(rezultat_rgx)

if rezultat and rezultat_rgx:
    print("E-mail i EduId su ispravni!")
